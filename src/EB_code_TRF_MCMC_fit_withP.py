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

        if 'Tess' in tel:

            telescope.location = 'Space'
            telescope.spacecraft_name = 'TESS'

        omega2_event.telescopes.append(telescope)
#         plt.scatter(data[:,0],data[:,1],label=tel)

#     plt.legend()
#     plt.show()


    # fancy = pyLIMA_fancy_parameters.StandardFancyParameters()
    usbl = USBL_model.USBLmodel(omega2_event,parallax=['Full',2460057],blend_flux_parameter='fblend')#
    

    #usbl with parallax
    # usbl = USBL_model.USBLmodel(omega2_event,parallax=['Full',2460053.9992544837],blend_flux_parameter='fblend')#

    #de = DE_fit.DEfit(usbl, display_progress=True, DE_population_size=1)
    #de.fit_parameters['tE'][1] = [0,500]
    #de.priors_parameters['tE'][1] = [0,500]

    #de.fit()
    #breakpoint()
    trf = TRF_fit.TRFfit(usbl)
    trf.fit_parameters['tE'][1] = [0,10000]
    trf.fit_parameters['piEN'][1] = [-5,5]
    trf.fit_parameters['piEE'][1] = [-5,5]

#     trf.model_parameters_guess = [ 2460063.12,
#                                        0.32,
#                                       47.09,
#                                       0.01,
#                                       1.17,
#                                       0.01,
#                                       1, -2.5, 3.]

    trf.model_parameters_guess = [2.46006440e+06, 3.09324405e-01, 6.17338486e+01, 6.41458468e-04,
       1.17113694e+00, 8.25145769e-03, 1.04209539e+00, 0.05, 0.05]

    trf.fit()
    trf.fit_outputs()
    print(trf.fit_results)

    import multiprocessing as mul
    pool_mcmc = mul.Pool(processes =30)

    mcmc = MCMC_fit.MCMCfit(usbl, MCMC_walkers = 3, MCMC_links = 100000)

#     mcmc = MCMC_fit.MCMCfit(usbl, MCMC_walkers = 2, MCMC_links = 100000)
    mcmc.fit_parameters['tE'][1] = [0,10000]
    mcmc.model_parameters_guess = list(trf.fit_results['best_model'])[:-4]
#     mcmc.model_parameters_guess = [ 2460063.12,
#                                        0.32,
#                                       47.09,
#                                       0.01,
#                                       1.17,
#                                       0.01,
#                                       1, -2.5, 3.]

    mcmc.fit(computational_pool = pool_mcmc)


    print(mcmc.fit_results)
    np.save('./EB_code_withP_results_last1.npy', mcmc.fit_results)

#     np.save('./EB_code_withP_NPpriors_results_100K.npy', mcmc.fit_results)

    print('done')

if __name__ == "__main__":
    time1 = tm.time()

    main()
    time_end = tm.time()
    print('time it took: ', (time_end-time1)/3600, ' hours')
