import pandas as pd
import numpy as np
import deep_decomp
from deep_decomp import deep_decomp
import torch
import os

def decomp_tool(datapath,dataname,kernel_list):
    # 检查并创建文件夹
    if not os.path.exists(dataname):
        os.makedirs(dataname)
        print(dataname + "文件夹已创建")

    data = pd.read_csv(datapath).iloc[:, 1:].values
    time = pd.read_csv(datapath).iloc[:, 0].values
    
    # 转换为PyTorch张量
    data_tensor = torch.FloatTensor(data).unsqueeze(0)
    
    # 初始化分解器，设置滑动窗口大小
    decomp = deep_decomp(kernel_list)
    
    # 进行序列分解
    seasonal_list, trend = decomp(data_tensor)
    original_columns = pd.read_csv(datapath).columns.tolist()
    time_column = original_columns[0]  # 原始时间列名
    data_columns = original_columns[1:]  # 原始数据列名

    #seasonal = pd.DataFrame(seasonal.squeeze(0).numpy())
    trend = pd.DataFrame(trend.squeeze(0).numpy())
    trend.columns = data_columns
    #seasonal = pd.concat([pd.DataFrame(time),seasonal],axis=1)
    trend = pd.concat([pd.DataFrame(time,columns=[time_column]),trend],axis=1)
    
    #seasonal.to_csv(dataname + '//seasonal.csv', index=False)
    trend.to_csv(dataname + '//trend.csv', index=False)

    for i,seasonal in enumerate(seasonal_list):
        seasonal = pd.DataFrame(seasonal.squeeze(0).numpy())
        # 获取原始文件的列名（假设第一列是时间列，其余是数据列）
        original_columns = pd.read_csv(datapath).columns.tolist()
        time_column = original_columns[0]  # 原始时间列名
        data_columns = original_columns[1:]  # 原始数据列名
        
        # 确保seasonal的列名与原始数据列名一致
        seasonal.columns = data_columns
        
        # 拼接时使用原始时间列名
        seasonal = pd.concat([pd.DataFrame(time, columns=[time_column]), seasonal], axis=1)
        seasonal.to_csv(dataname + '//' + str(kernel_list[i]) + '_seasonal.csv', index=False)
    
    print(f"分解完成，季节分量保存在{dataname}//seasonal.csv,趋势分量保存在{dataname}//trend.csv")

if __name__ == "__main__":
    datapath = "dataset/electricity.csv"
    dataname = "electricity_origin"
    decomp_tool(datapath,dataname)


