import torch 
import torch.nn as nn
from series_decomp import series_decomp

class deep_decomp(nn.Module):
    def __init__(self, kernel_list):
        super(deep_decomp, self).__init__()

        self.decomps = nn.ModuleList()
        for kernel_size in kernel_list:
            self.decomps.append(series_decomp(kernel_size=kernel_size,period=24))


    def forward(self, x):
        season_list = []
        trend = x
        for decomp in self.decomps:
            season, trend = decomp(trend)

            season_list.append(season)
        return season_list, trend
        

        