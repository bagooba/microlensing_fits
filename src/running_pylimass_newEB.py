
### Import libraries

import numpy as np
from pyLIMA.pyLIMASS import SourceLensProbabilities
import matplotlib.pyplot as plt
from astropy.coordinates import SkyCoord
import astropy.units as u



chain = np.load('pyLIMASS_chains_Gaia23bra.npy')


breakpoint()
### Collect observables


RA = 155.629458* u.deg
Dec =-63.263919* u.deg


Gs = 20.26
eGs = 0.1


Gmag = 19.3824
eGmag = 0.1

G_BPmag = 19.8231 
eG_BPmag = 0.1

G_RPmag = 18.5553 
eG_RPmag = 0.1



mu_ra_s = -3.2543 #mas/yr
e_mu_ra_s =  0.2610

mu_dec_s = 1.5670 
e_mu_dec_s = 0.2564

#converting ra and dec proper motion to geocentric north and east


pm_ra_cosdec = -3.2543 * u.mas/u.yr
pm_ra_cosdec_err = 0.2610 * u.mas/u.yr
pm_dec = 1.5670 * u.mas/u.yr
pm_dec_err = 0.2564 * u.mas/u.yr

coord = SkyCoord(
    ra=RA,
    dec=Dec,
    pm_ra_cosdec=-3.2543 * u.mas/u.yr,
    pm_dec=1.5670 * u.mas/u.yr,
    frame='icrs'
)


# Compute total proper motion and position angle

pm_total = np.hypot(pm_ra_cosdec, pm_dec)
pa_rad = np.arctan2(pm_ra_cosdec.value, pm_dec.value)  # position angle in radians
# pa = coord.position_angle(coord.directional_offset_by(coord.pm_ra_cosdec, coord.pm_dec))


# Convert to north/east components
pm_north = pm_total * np.cos(pa_rad)
pm_east = pm_total * np.sin(pa_rad)

# Error propagation using partial derivatives
d_pm_total_pm_ra = pm_ra_cosdec / pm_total
d_pm_total_pm_dec = pm_dec / pm_total

# Derivatives of position angle
denom = (pm_ra_cosdec**2 + pm_dec**2)
d_pa_pm_ra = pm_dec / denom
d_pa_pm_dec = -pm_ra_cosdec / denom
# Propagate errors to pm_north and pm_east
pm_north_err = np.sqrt(
    (np.cos(pa_rad) * d_pm_total_pm_ra * pm_ra_cosdec_err)**2 +
    (np.cos(pa_rad) * d_pm_total_pm_dec * pm_dec_err)**2 +
    (-pm_total * np.sin(pa_rad) * d_pa_pm_ra * pm_ra_cosdec_err)**2 +
    (-pm_total * np.sin(pa_rad) * d_pa_pm_dec * pm_dec_err)**2
)

pm_east_err = np.sqrt(
    (np.sin(pa_rad) * d_pm_total_pm_ra * pm_ra_cosdec_err)**2 +
    (np.sin(pa_rad) * d_pm_total_pm_dec * pm_dec_err)**2 +
    (pm_total * np.cos(pa_rad) * d_pa_pm_ra * pm_ra_cosdec_err)**2 +
    (pm_total * np.cos(pa_rad) * d_pa_pm_dec * pm_dec_err)**2
)
# mu_ra_s = -3.2543 #mas/yr
# e_mu_ra_s =  0.2610

# mu_dec_s = 1.5670 
# e_mu_dec_s = 0.2564

# mu_total_s = np.sqrt(mu_dec_s**2 +( mu_ra_s*np.cos(dec))**2)
# e_mu_total_s = np.sqrt(((mu_ra_s+e_mu_ra_s)**2) +((mu_dec_s*e_mu_dec_s)**2))/np.sqrt((mu_dec_s**2)+(mu_ra_s**2))




# angle = mu_ra_s*np.cos(dec)/mu_total_s
# e_angle = angle*(np.sqrt((e_mu_ra_s/mu_ra_s)**2 + (e_mu_total_s/mu_total_s)**2))

# theta_mu = np.arcsin(angle)
# e_theta_mu = abs(np.arcsin(angle + e_angle) - theta_mu)



# mu_sN = mu_total_s*np.cos(theta_mu)
# e_npcos = abs(np.cos(theta_mu+e_theta_mu) - np.cos(theta_mu))
# e_mu_sN = abs(mu_sN * np.sqrt( (e_npcos/np.cos(theta_mu))**2 + (e_mu_total_s/mu_total_s)**2))


# mu_sE = mu_total_s*np.sin(theta_mu)
# e_npsin = abs(np.sin(theta_mu+e_theta_mu) - np.sin(theta_mu))
# e_mu_sE = abs(mu_sE * np.sqrt( (e_npsin/np.cos(theta_mu))**2 + (e_mu_total_s/mu_total_s)**2))
# e_mu_sE = 0.1*abs(mu_sE)

from uncertainties import ufloat
from uncertainties.umath import log10



tE =ufloat(61.71191, np.mean([6.43144, 17.83361]))
logtE_both = log10(tE)
logtE = logtE_both.n
elogtE = logtE_both.s

rho =ufloat(0.00063, np.mean([0.00023, 0.00006]))
logrho_both = log10(rho)
logrho_s = logrho_both.n
elogrho_s = logrho_both.s




# elogrho_s  = 0.1*abs(logrho_s) 



# In[23]:


# print(e_mu_ra_s, mu_ra_s)


# In[ ]:


### Generate samples and create observables

d_musN = np.random.normal(pm_north.value, pm_north_err.value,50000)
d_musE = np.random.normal(pm_east.value, pm_east_err.value,50000)

logte = np.random.normal(logtE,elogtE,50000)


mags_source = {'Gmag':np.random.normal(Gs,eGs,50000)}
mags_base = {'Gmag':np.random.normal(Gmag,eGmag,50000),'G_BPmag':np.random.normal(G_BPmag,eG_BPmag,50000),'G_RPmag':np.random.normal(G_RPmag,eG_RPmag,50000)}

# obs = {'mu_sN':d_musN,'mu_sE':d_musE ,'log10(rho_s)':np.random.normal(logrho_s,elogrho_s,10000),'mags_source':mags_source,'mags_baseline':mags_baseline}
obs = {'mu_sN':d_musN,'mu_sE':d_musE , 'log10(t_E)': logte,'log10(rho_s)':np.random.normal(logrho_s,elogrho_s,50000),'mags_source':mags_source,'mags_baseline':mags_base}

### Create the pyLIMASS object

SLP = SourceLensProbabilities(obs,stellar_lens=True)

### Create the GM object
SLP.generate_GM()

### Restrict to Ds<15 kpc

SLP.bounds[1] = [0.0,15]
SLP.update_priors()

### Find maximum likelihood region

results = SLP.de(popsize=2)

### Check if model is plausible
metric = SLP.model_is_plausible(results['x'])

### Explore posterior with MCMC
seed = results['x']
sampler = SLP.mcmc([seed],n_chains=5000, n_walkers=3)
chain = sampler.get_chain()
chains=np.zeros((5000, 48, 17))
chains[:,:,:-1] = chain
chains[:,:,-1] = sampler.get_log_prob()
print('log probability: ', chains[:, :, -1])


np.save('pyLIMASS_chains_Gaia23bra.npy', chains)

# print('done 1! now 2 (no tE)')



