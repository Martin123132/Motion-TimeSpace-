# A specific prediction from the momentum and energy equations

Hold the background fixed and project only the three supplied collision-source columns. No algebraic energy/current offsets, U or slip occur in this column, so b=0. Thomson exchange directly enters the photon energy derivative as −opacity × collision_heat. In the W row (photon plus mass-weighted baryon momentum), the two independent incident slots occur as +opacity × collision_b and −opacity × collision_ph. The relative-velocity row B can be driven but has no weight in this zero-state constraint contraction. The fixed background energy weight for the photon density row and momentum weight for W are both e_gamma. No change to opacity, the linear drag operator, or the microscopic bank is permissible.

Consequently the full contribution to r′ from these inputs alone is

    r′_coll = (e_gamma opacity / D) [ −collision_heat/2 + beta (collision_b − collision_ph) ],
    beta = 3 H/(2 k²).

Test this against the independently saved source columns at every epoch on each grid, using the appropriate D for each matched model. With zero incoming sector state, the lapse difference obeys L′+H L=−r′_coll. Integrate directly as L=−exp(−I) ∫ exp(I) r′_coll dη, I=∫H dη, rather than the two-variable curvature integrator used in the main test. Propagate each term's (L′,L) through scattering. Freeze before comparing with the previously projected collision sector. Report separate heat and two momentum slots (and their vector sum). This tests which terms survive **in the retained variables**; a nonzero residual here does not by itself show physical nonconservation. A separate reconstruction of interaction work already present in non-collision stress columns would be needed to decide that.
