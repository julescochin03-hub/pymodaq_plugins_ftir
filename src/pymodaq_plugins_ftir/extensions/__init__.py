# -*- coding: utf-8 -*-
"""
Created the 01/06/2023

@author: Sebastien Weber
"""
import numpy as np
from qtpy import QtWidgets

from pymodaq.utils.custom_ext import CustomExt
from pymodaq_gui.utils.dock import Dock
from pymodaq_gui.plotting.data_viewers.viewer1D import Viewer1D
from pymodaq_data.data import DataToExport, DataRaw, Axis
from pymodaq_utils.logger import set_logger, get_module_name

logger = set_logger(get_module_name(__file__))


class FTIRExtension(CustomExt):
