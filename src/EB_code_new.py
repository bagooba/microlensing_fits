import numpy as np
import matplotlib.pyplot as plt

#we are importing some of the plot categories we are planning to use
import multiprocessing as mu
from pyLIMA import event
from pyLIMA import telescopes
from pyLIMA.fits import LM_fit
from pyLIMA.fits import MCMC_fit
from pyLIMA.fits import DE_fit
from pyLIMA.fits import TRF_fit

from pyLIMA.models import PSPL_model, pyLIMA_fancy_parameters
from pyLIMA.models import USBL_model
#in v2 we need to separately call plots.
from pyLIMA.outputs import pyLIMA_plots
from pyLIMA import toolbox

from pyLIMA.fits import MINUIT_fit, MCMC_fit

import multiprocessing as mul
import multiprocessing as mul
from astropy.time import Time
from typing import List, Dict, Tuple, Union
import time as tm

    
def main():

    #We need to define 
    omega2_event = event.Event(ra=155.62945,dec=   -63.26392)  
    omega2_event.name = 'Gaia23bra'


    for tel in ['Gaia_G.dat','TESS_T.dat']:
    # for tel in ['lc_2023hqh_cleaned_2457000.dat']:
    # for tel in ['Gaia_G.dat']:
    # for tel in ['Tess_T.dat']:

        data = np.loadtxt('./'+tel)
    #     if 'Tess' in tel:
    #         data = data[::10]


        telescope = telescopes.Telescope(name=tel[:-4], 
                                         camera_filter=tel[-4], 
                                         lightcurve = data,
                                         lightcurve_names = ['time','mag','err_mag'],
                                         lightcurve_units = ['JD','mag','err_mag'],)

        if 'Gaia' in tel:

            telescope.location = 'Space'
            telescope.spacecraft_name = 'Gaia'

        if 'TESS' in tel:

            telescope.location = 'Space'
            telescope.spacecraft_name = 'TESS'

        omega2_event.telescopes.append(telescope)


    fancy = pyLIMA_fancy_parameters.StandardFancyParameters()

    usbl = USBL_model.USBLmodel(omega2_event,parallax=['None',2460061],blend_flux_parameter='ftotal',fancy_parameters = fancy)

    trf = TRF_fit.TRFfit(usbl)
    trf.model_parameters_guess = [ 2460061.9945,
                                  0.30408,
                                  1.63231,
                                  -3.0676,
                                  0.06391,
                                  -1.7687,
                                  0.95426]#,0,0]
#     trf.model_parameters_guess = [ 2.46006199e+06,  3.04080000e-01,  1.63231000e+00, -3.06760000e+00,
#         6.39100000e-02, -1.76870000e+00,  9.54260000e-01]#, -4.92589058e-01,
#        # 3.47500254e-01]
        
    #trf.model_parameters_guess = [ 2.46006199e+06,  -3.04080000e-01,  1.63231000e+00, -3.06760000e+00,
    #    6.39100000e-02, -1.76870000e+00,  -9.54260000e-01+2*np.pi, -4.92589058e-01,
    #    3.47500254e-01]
#    #trf.model_parameters_guess = [2.46006337e+06,  3.21982095e-01,  np.log10(5.62117055e+01),  np.log10(6.73703583e-04),
#    #    np.log10(1.17644745e+00),  np.log10(1.02949107e-02),  1.06299756e+00,0,0]

#    #trf.model_parameters_guess = [2460056.9961,  0.1019,  1.8134,-3.4163,-0.03,-2.66,3.759,0.21,0.22]
    #trf.fit_parameters['piEN'][1] = [-5,5]
    #trf.fit_parameters['piEE'][1] = [-5,5]
    trf.fit()
    #
    
#    trf.fit_outputs()
#    print(trf.fit_results)
#     breakpoint()
    import multiprocessing as mul
    pool_mcmc = mul.Pool(processes =15)

#    de = DE_fit.DEfit(usbl, display_progress=True, DE_population_size=5,loss_function='chi2')    
#    count = 0
#    for i in de.fit_parameters.keys():
#        if ('pi' not in i) :#& ('t0' not in i):
#        
#            de.fit_parameters[i][1] = [trf.model_parameters_guess[count]*0.9,trf.model_parameters_guess[count]*1.1]
#            count += 1
#    de.fit_parameters['t0'][1] = [trf.model_parameters_guess[0]-10,trf.model_parameters_guess[0]+10]
#    de.fit_parameters['piEN'][1] = [-5,5]
#    de.fit_parameters['piEE'][1] = [-5,5]
#    de.priors_parameters['piEN'][1] = [-5,5]
#    de.priors_parameters['piEE'][1] = [-5,5]
#    #de.fit_parameters['t0'][1] += 300
#    #de.priors_parameters['t0'][1][1] += 300
#    
#    de.fit(computational_pool = pool_mcmc)


    mcmc = MCMC_fit.MCMCfit(usbl, MCMC_walkers = 2, MCMC_links = 10000)

    mcmc.model_parameters_guess = list(trf.fit_results['best_model'])[:-4]
    
    mcmc.fit(computational_pool = pool_mcmc)

    np.save('./EB_code_run'+'_last'+'.npy', mcmc.fit_results['MCMC_chains_with_fluxes'])
    
#     breakpoint()         


if __name__ == "__main__":
    time1 = tm.time()

    main()
    time_end = tm.time()
    print('time it took: ', (time_end-time1)/3600, ' hours')
