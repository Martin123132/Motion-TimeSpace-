# Predict the material and geometric work without differentiating the target stresses

Window 89.65–90.4 conformal Mpc; use the padded matched native history, all 782 mode magnitudes and five saved external projections. Hold the incident sources, original two gravity grids, matched models (metric work disabled/enabled), early amplitudes, photon transfer and 0.5% gate fixed. No feedback from a target to the equations. This is an internal consistency test, not an independent sky prediction.

Use e_b,e_g in the conformally weighted code convention, R=e_b/e_g, κ the opacity, S_g the negative native photon shear, s=V_g−4V_b/3. The first-order equations in the retained variables give

    D_b′=−k² V_b,    D_g′=−k² V_g+4φ′,    φ′=−F−Hψ,
    B=−H V_b+ψ+δp_b/ρ_b,    G=(D_g+2S_g+4ψ)/3,
    V_b′=B+κs/R,              V_g′=G−κs,
    e_b′=−H e_b,              e_g′=−2H e_g.

Use the supplied native baryon pressure variable, not a fitted sound speed. In addition to direct Thomson drag test two separate prescriptions: (1) conserving the weighted momentum and taking the leading tight-coupling derivative s′=0; (2) conserving the same momentum but supplying s′ from a spline of the first-order slip. Specifically V_b′=(G+RB−s′)/(R+4/3) and V_g′=s′+4V_b′/3. The latter is a conditional diagnostic, not an equation-derived slip prediction. A no-shear and a no-expansion-weight control use the same data.

Differentiate the actual quadratic offsets with the product rule:
E_b=e_b[3P(φ,D_b)+7.5P(φ,φ)+grad(V_b,V_b)/2], E_g=4e_g[P(φ,D_g)−P(φ,φ)], J_b=e_b dv(D_b+3φ,V_b), J_g=3e_g dv(φ,V_g). Do not insert the drag derivative a second time. Rebuild the uncorrected native geometric source U=−k²P(φ,φ)+2 lap(φ,φ)−grad(φ,φ)/2+1.5P(F,F) and differentiate on each leg. F′ is supplied from the native first-order flux history, not newly derived. Check Q and Fq amplitudes against their native projections. Restore the independently prepared U correction only in the subsequent single-probe gravity readout.

Freeze rates and primitive values before opening the archived quadratic source table. Compare rates to independently differentiated table values at native epochs, using cubic and quintic splines and reporting their spread. Test each probe and aggregate without hiding failures in an average. For the photon projection combine reconstructed U and material work with the saved zero-state responses to U,Q,Fq,baryons,photons and collisions. The other sectors, homogeneous launch and resolved reference stay separate. Compare the signed energy/current vector to the same group from the previous projection and the reconstructed full discrepancy to its saved value on the original scale. Report both the accuracy of the reconstruction on its own scale and whether the actual full gap passes; never use the reconstruction to subtract the gap.
