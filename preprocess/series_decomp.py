import torch
import torch.nn as nn
import torch.nn.functional as F
import math

class moving_avg(nn.Module):
    """
    Moving average block to highlight the trend of time series
    """
    def __init__(self, kernel_size, stride):
        super(moving_avg, self).__init__()
        self.kernel_size = kernel_size
        self.avg = nn.AvgPool1d(kernel_size=kernel_size, stride=stride, padding=0)

    def forward(self, x):          #x: [Batch, Input length, Channel]
        # padding on the both ends of time series
        padding = (self.kernel_size - 1) // 2
        front = x[:, 0:1, :].repeat(1, padding, 1)
        end = x[:, -1:, :].repeat(1, padding, 1)
        # Add one more padding if kernel_size is even
        if self.kernel_size % 2 == 0:
            end = torch.cat([end, x[:, -1:, :]], dim=1)
        x = torch.cat([front, x, end], dim=1)
        x = self.avg(x.permute(0, 2, 1))
        x = x.permute(0, 2, 1)
        return x


class series_decomp(nn.Module):
    """
    Series decomposition block
    """
    def __init__(self, kernel_size, period):
        super(series_decomp, self).__init__()
        self.moving_avg = moving_avg(kernel_size, stride=1)
        self.period = period
        self.kernel_size = kernel_size

    def forward(self, x):
        moving_mean = self.moving_avg(x)
        res = x - moving_mean
        if self.kernel_size / 2 > self.period:
            mid_res = res[:, self.period:-self.period, :]
            repeat_res = mid_res[:, :self.period, :]
            res = torch.cat([repeat_res, mid_res, repeat_res], dim=1)
            moving_mean = x - res
        else:
            pass


        return res, moving_mean