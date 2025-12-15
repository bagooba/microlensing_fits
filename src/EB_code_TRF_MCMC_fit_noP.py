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
#         plt.scatter(data[:,0],data[:,1],label=tel)

#     plt.legend()
#     plt.show()


    # fancy = pyLIMA_fancy_parameters.StandardFancyParameters()

    usbl = USBL_model.USBLmodel(omega2_event,blend_flux_parameter='fblend')#

    #usbl with parallax
    # usbl = USBL_model.USBLmodel(omega2_event,parallax=['Full',2460053.9992544837],blend_flux_parameter='fblend')#

    #de = DE_fit.DEfit(usbl, display_progress=True, DE_population_size=1)
    #de.fit_parameters['tE'][1] = [0,500]
    #de.priors_parameters['tE'][1] = [0,500]

    #de.fit()
    #breakpoint()
    trf = TRF_fit.TRFfit(usbl)
    trf.fit_parameters['tE'][1] = [0,10000]
    trf.fit_parameters['u0'][1] = [0.01,.5]

    ##trf.fit_parameters['piEN'][1] = [-100,100]
    ##trf.fit_parameters['piEE'][1] = [-100,100]
    trf.model_parameters_guess = [2.46006440e+06, 3.09324405e-01, 6.17338486e+01, 6.41458468e-04,
       1.17113694e+00, 8.25145769e-03, 1.04209539e+00]
    
#     trf.model_parameters_guess =[2460059.41,
#                                  0.32,
#                                  38.86,
#                                  0.001,
#                                  1.16,
#                                  0.02,
#                                  1.11]



    trf.fit()
    trf.fit_outputs()
    print(trf.fit_results)

    
    
    import multiprocessing as mul
#     pool_de = mul.Pool(processes =30)
    
    

#     de = DE_fit.DEfit(usbl, DE_population_size= 10, display_progress = True)

# #     mcmc = MCMC_fit.MCMCfit(usbl, MCMC_walkers = 2, MCMC_links = 100000)
#     de.fit_parameters['tE'][1] = [0,10000]
#     de.fit_parameters['u0'][1] = [0.0001,.5]

#     de.model_parameters_guess = list(trf.fit_results['best_model'])[:-4]
# #     mcmc.model_parameters_guess = [2460059.41,
# #                                      0.32,
# #                                      38.86,
# #                                      0.001,
# #                                      1.16,
# #                                      0.02,
# #                                      1.11]

#     de.fit(computational_pool = pool_de)

#     print(de.fit_results)

    

    mcmc = MCMC_fit.MCMCfit(usbl, MCMC_walkers = 3, MCMC_links = 200000)

#     mcmc = MCMC_fit.MCMCfit(usbl, MCMC_walkers = 2, MCMC_links = 100000)
    mcmc.fit_parameters['tE'][1] = [0,10000]
    mcmc.fit_parameters['u0'][1] = [0.01,.5]

    mcmc.model_parameters_guess = list(trf.fit_results['best_model'])[:-4]
#     mcmc.model_parameters_guess = [2460059.41,
#                                      0.32,
#                                      38.86,
#                                      0.001,
#                                      1.16,
#                                      0.02,
#                                      1.11]
    pool_mcmc = mul.Pool(processes =30)


    mcmc.fit(computational_pool = pool_mcmc)


    print(mcmc.fit_results)
    np.save('./EB_code_noP_results_last6.npy', mcmc.fit_results)

#     np.save('./EB_code_noP_results_100k.npy', mcmc.fit_results)

    print('done')

if __name__ == "__main__":
    time1 = tm.time()

    main()
    time_end = tm.time()
    print('time it took: ', (time_end-time1)/3600, ' hours')
