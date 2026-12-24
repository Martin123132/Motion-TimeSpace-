"""Verify the December 24 science release with stdlib, optionally from an exact Git revision."""
import argparse
import csv
import hashlib
import io
import json
import subprocess
import zipfile
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath

ROOT=Path(__file__).resolve().parents[1]
PREFIX='research-programme/updates/20261224'
digest=lambda data:hashlib.sha256(data).hexdigest()
def check(condition,message):
    if not condition:raise ValueError(message)
def rows(data):return list(csv.DictReader(io.StringIO(data.decode('utf-8-sig'),newline='')))
def safe(path):
    p=PurePosixPath(path)
    check(path and not p.is_absolute() and '..' not in p.parts and ':' not in path and '\\' not in path and p.as_posix()==path,path)
    return p
class Store:
    def __init__(self,ref):
        self.proc=None
        if ref:
            revision=subprocess.check_output(['git','rev-parse','--verify',ref+'^{tree}'],cwd=ROOT,text=True).strip()
            raw=subprocess.check_output(['git','ls-tree','-rz',revision,'--',PREFIX],cwd=ROOT)
            self.files={}
            for line in raw.split(b'\0'):
                if not line:continue
                header,path=line.split(b'\t',1);mode,kind,oid=header.split()
                check(mode==b'100644' and kind==b'blob',path)
                self.files[path.decode()[len(PREFIX)+1:]]=oid
            self.proc=subprocess.Popen(['git','cat-file','--batch'],cwd=ROOT,stdin=subprocess.PIPE,stdout=subprocess.PIPE)
        else:
            location=ROOT/PREFIX
            self.files={p.relative_to(location).as_posix():p for p in location.rglob('*') if p.is_file() and not p.is_symlink()}
    def get(self,name):
        safe(name);value=self.files[name]
        if self.proc is None:return value.read_bytes()
        self.proc.stdin.write(value+b'\n');self.proc.stdin.flush()
        oid,kind,length=self.proc.stdout.readline().split();check(oid==value and kind==b'blob',name)
        data=self.proc.stdout.read(int(length));check(len(data)==int(length) and self.proc.stdout.read(1)==b'\n',name);return data
    def close(self):
        if self.proc:
            self.proc.stdin.close();self.proc.stdout.close();check(self.proc.wait()==0,'git cat-file failed')

def check_scores(store, catalogue):
    """Recompute selected main-work scores, without executing any archived analysis."""
    import math

    def table(stage, member):
        folder = next(item['reader'].rsplit('/', 1)[0] for item in catalogue if item['stage'] == stage)
        with zipfile.ZipFile(io.BytesIO(store.get(folder + '/evidence-001.zip'))) as archive:
            return rows(archive.read(member))

    def unique(records, **criteria):
        matches = [row for row in records if all(row[key] == value for key, value in criteria.items())]
        check(len(matches) == 1, criteria)
        return matches[0]

    overlap = table('mts-redshift-drift-training-uncertainty-20261127', 'overlap.csv')
    half = next(row for row in overlap if float(row['z']) == 0.5 and float(row['cut']) > 3)
    gap = float(half['scalar_best']) - float(half['lcdm_best'])
    width = min(float(half['scalar_high']), float(half['lcdm_high'])) - max(float(half['scalar_low']), float(half['lcdm_low']))
    check(round(gap, 6) == -0.370202 and round(width, 6) == 0.206320, 'z=0.5 profile ranges')

    survey = 'mts-published-survey-drift-reach-20261127'
    bins = table(survey, 'retained-bins.csv')
    check(len(bins) == 11 and all(0 < float(row['z']) <= 3 for row in bins), 'drift design')
    pairs = [(float(row['mts10']) / float(row['sigma10']), float(row['lcdm10']) / float(row['sigma10'])) for row in bins]
    scale = sum(signal * template for signal, template in pairs) / sum(template ** 2 for signal, template in pairs)
    separation = math.sqrt(sum((signal - scale * template) ** 2 for signal, template in pairs))
    fixed = unique(table(survey, 'reach.csv'), design='joint_in_range', scenario='published',
                   generating='ParentScalar_Lambda_zero', alternative='LCDM', scope='fixed_best')
    check(scale > 0 and abs(separation - float(fixed['score'])) < 1e-9, 'weighted drift shape')
    radio = table('mts-radio-zero-point-drift-threshold-20261127', 'thresholds.csv')
    sigma = float(unique(radio, h0_fraction='0.05')['max_radio_sigma_cm_s_per_decade'])
    check(round(sigma, 5) == 0.04287, 'radio threshold')

    energy = table('mts-reserved-fifth-energy-test-20261127', 'scores.csv')
    scores = defaultdict(dict)
    nulls = 0
    for row in energy:
        prediction = complex(float(row['forecast_re']), float(row['forecast_im']))
        target = complex(float(row['target_re']), float(row['target_im']))
        if row['model'] == 'cold':
            check(prediction == target == 0 and not row['relative_error_pct'], 'cold null')
            nulls += 1
            continue
        error = 100 * abs(prediction - target) / abs(target)
        check(abs(error - float(row['relative_error_pct'])) < 1e-10, 'energy comparison')
        scores[row['window'], row['grid'], row['mesh']][row['method']] = error
    check(len(energy) == 36 and nulls == 12 and len(scores) == 8, 'energy coverage')
    for panel in scores.values():
        check(panel['field'] < min(panel['slope'], panel['constant']), 'energy controls')

    gravity = table('mts-forward-wave-shear-20261209', 'scored-windows.csv')
    decisions = Counter()
    for row in gravity:
        residual = complex(float(row['updated_re']), float(row['updated_im']))
        error = 100 * abs(residual) / float(row['norm'])
        margin = float(row['margin_pp'])
        check(margin >= 0 and abs(error - float(row['after_pct'])) < 1e-10, 'gravity score')
        verdict = 'pass' if error + margin <= 0.5 else 'miss' if error - margin > 0.5 else 'unresolved'
        check(verdict == row['verdict'], 'gravity margin')
        decisions[row['model'], row['left'], verdict] += 1
    check(decisions == {('heavy', '192', 'pass'): 8, ('heavy', '448', 'miss'): 8,
                        ('cold', '192', 'pass'): 4, ('cold', '448', 'pass'): 4}, 'gravity decisions')
    return dict(drift_gap_cm_s_per_decade=round(gap, 6), fixed_shape_distance=round(separation, 6),
                energy_rows=len(energy), gravity_rows=len(gravity))

def verify(store):
    covered={'ROOT-SHA256.csv'};parts=rows(store.get('ROOT-SHA256.csv'));digests={}
    for part in parts:
        key=part['path'];check(key not in covered,key);covered.add(key);content=store.get(key)
        check(digest(content)==part['sha256'],key);entries=rows(content);check(len(entries)==int(part['rows'])<=250,key)
        for ent in entries:
            name=ent['path'];check(name not in covered,name);covered.add(name);data=store.get(name)
            check(len(data)==int(ent['bytes']) and digest(data)==ent['sha256'],name);digests[name]=ent['sha256']
    check(covered==set(store.files),'tree differs from complete digest index')
    dirs=defaultdict(set)
    for name in covered:
        path=safe(name)
        for parent in path.parents:dirs[parent].add(path.relative_to(parent).parts[0])
    maximum=max(map(len,dirs.values()));check(maximum<=100,('crowded directory',maximum))
    catalogue=rows(store.get('stages.csv'));summary=json.loads(store.get('release.json'));counts=Counter()
    check(len(catalogue)==len({r['stage'] for r in catalogue})==summary['stages'],'stage count')
    check(len(catalogue)==46 and summary['through']=='mts-forward-wave-shear-20261209','unexpected release')
    check({stage['date'] for stage in catalogue}==set(summary['dates']), 'dates')
    check({'README.md','clock/REPORT.md'}<=covered, 'missing report')
    used_packs=set();total=0;max_members=0
    for stage in catalogue:
        reader=stage['reader'];check(reader in covered,reader);folder=reader.rsplit('/',1)[0]+'/'
        inventories=sorted(n for n in covered if n.startswith(folder+'inventory-') and n.endswith('.csv'))
        receipts=[];seen=set();packed=defaultdict(dict);loose=set()
        for number,inv in enumerate(inventories,1):
            check(inv==folder+f'inventory-{number:02}.csv',inv)
            entries=rows(store.get(inv));check(0<len(entries)<=700,inv);receipts.extend(entries)
        for r in receipts:
            name=r['source'];safe(name);check(name not in seen,name);seen.add(name)
            h=r['expected_sha256'];check(len(h)==64 and all(ch in '0123456789abcdef' for ch in h),name)
            disp=r['disposition'];counts[disp]+=1
            if name==stage['authority']:check(h==stage['authority_sha256'],name)
            if disp not in ('original','reading-copy'):
                check(not any(r[k] for k in ('artifact','member','public_sha256','public_bytes')),name);continue
            pub=r['public_sha256'];n=int(r['public_bytes']);check(disp!='original' or (pub==h and n==int(r['source_bytes'])),name)
            artifact=folder+str(safe(r['artifact']));check(artifact in covered,artifact)
            if r['member']:
                member=str(safe(r['member']));check(member not in packed[artifact],member);packed[artifact][member]=(n,pub)
            else:check(digests[artifact]==pub and len(store.get(artifact))==n and artifact not in loose,artifact);loose.add(artifact)
        check(sum(r['disposition']=='original' for r in receipts)==int(stage['original']) and sum(r['disposition']=='reading-copy' for r in receipts)==int(stage['reading_copies']) and len(receipts)-int(stage['original'])-int(stage['reading_copies'])==int(stage['withheld']),folder)
        check(stage['authority'] in seen and reader in loose and len(receipts)==int(stage['source_records']),folder)
        check(len(loose)+sum(map(len,packed.values()))==int(stage['original'])+int(stage['reading_copies']),folder)
        check(set(inventories)|loose|set(packed)=={n for n in covered if n.startswith(folder)},folder)
        for path,members in packed.items():
            with zipfile.ZipFile(io.BytesIO(store.get(path))) as z:
                entries=z.namelist();check(len(entries)==len(members)<=70 and set(entries)==set(members),path)
                max_members=max(max_members,len(entries))
                for member,(length,sha) in members.items():
                    obj=z.read(member);check(len(obj)==length and digest(obj)==sha,path+'/'+member)
            used_packs.add(path)
        total+=len(receipts)
    check(dict(counts)==summary['dispositions'] and total==summary['total_records'],'inventory totals')
    return dict(scores=check_scores(store,catalogue),stages=len(catalogue),source_records=total,originals=counts['original'],reading_copies=counts['reading-copy'],
                packs=len(used_packs),max_pack_members=max_members,release_files=len(covered),max_directory_entries=maximum)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--rev',help='verify published Git blobs, not the working copy');args=p.parse_args()
    store=Store(args.rev)
    try:print(json.dumps(verify(store),indent=2))
    finally:store.close()
