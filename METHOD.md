# Original analysis routines

Selected functions from the first implementation, zhai_prior.py. These excerpts show the method and depend on the original analysis environment. Use [the standalone program](reproduce.py) for the limited offline replay.

~~~python
def vectors(names, a, ignore, om_reading, la_reading):
    w, col = columns(names, a, ignore)
    h = col("H0") / 100
    om = col("omegam") if om_reading == "M1_omegam_column" else (col("omegabh2") + col("omegach2")) / h ** 2
    dm = col("DAstar") * 1000.0  # comoving angular-diameter distance to z*, Mpc (CAMB derived DAstar in Gpc)
    R = np.sqrt(om) * col("H0") * dm / C_KM_S
    if la_reading == "L1_DAstar_over_rstar":
        la = np.pi * dm / col("rstar")
    elif la_reading == "L2_thetastar":
        la = np.pi / (col("thetastar") / 100)
    else:
        la = np.pi / (col("theta") / 100)
    X = np.vstack([R, la, col("omegabh2"), col("omegach2"), col("nnu")]).T
    return w, X

def wstats(w, X):
    m = np.average(X, axis=0, weights=w)
    d = X - m
    C = (w[:, None] * d).T @ d / w.sum()
    return m, C
~~~
