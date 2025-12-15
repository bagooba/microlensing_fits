### First import the required libraries
# %matplotlib widget

import matplotlib.pyplot as plt
import numpy as np
from pyLIMA.fits import DE_fit
from pyLIMA.fits import TRF_fit
from pyLIMA.fits import LM_fit

from pyLIMA.models import PSPL_model
from pyLIMA.models import USBL_model, pyLIMA_fancy_parameters, FSBL_model
from pyLIMA.outputs import pyLIMA_plots

from pyLIMA import event
from pyLIMA import telescopes
import pandas as pd

import pyLIMA
print(pyLIMA.__file__)

import numpy as np
import matplotlib.pyplot as plt
import os, sys
import pandas as pd

from pyLIMA import event
from pyLIMA import telescopes

import lightkurve as lk
import pandas as pd

import ipywidgets 
import warnings
warnings.filterwarnings("ignore")

your_event = event.Event(ra=155.629458,  dec=-63.263919,)
your_event.name = 'GAIA23bra_b'

data_TESS = np.loadtxt('./TESS_s64.dat')
data_TESS = data_TESS[::10]

telescope_TESS = telescopes.Telescope(name='TESS', camera_filter='TESS',  lightcurve=data_TESS.astype('float'), 
                                 lightcurve_names = ['time','mag','err_mag'],
                                lightcurve_units = ['BJD','mag','mag'])

telescope_TESS.location = 'Space'
telescope_TESS.spacecraft_name = 'TESS'
your_event.telescopes.append(telescope_TESS)

import multiprocessing as mul
pool = mul.Pool(processes = 30)

fancy = pyLIMA_fancy_parameters.StandardFancyParameters()
usbl = USBL_model.USBLmodel(your_event,fancy_parameters=fancy)#, parallax=['Full', T0_init+3])


fit_DE = DE_fit.DEfit(usbl, display_progress=True)

fit_DE.fit_parameters['t0'][1] = [2460058, 2460063] # t0 limits
fit_DE.fit_parameters['u0'][1] = [ 0.05, 0.5] # u0 limits
fit_DE.fit_parameters['log_tE'][1] = [1, 1.8] # logtE limits in days
# fit_DE.fit_parameters['log_rho'][1] = [-3.3, -1.3] # logrho
# fit_DE.fit_parameters['log_separation'][1] = [-5., 7.] # logs limits
# fit_DE.fit_parameters['log_mass_ratio'][1] = [-8.0, 3.] # logq limits
# fit_DE.fit_parameters['alpha'][1] = [-3.14, 3.14] # alpha limits (in radians)
# fit_DE.fit_parameters['piEN'][1] = [-0.5, 0.5]
# fit_DE.fit_parameters['piEE'][1] = [-0.5, 0.5]


fit_DE.fit(computational_pool = pool, )
np.save('DE_gaia23bra-USBL.npy', fit_DE.fit_results)
np.save('best_DE_gaia23bra-USBL.npy', fit_DE.fit_results['best_model'])


