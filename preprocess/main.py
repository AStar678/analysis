from decomp_tool import decomp_tool as dt 
# from visualize import visualize as vz
import os



if __name__ == "__main__":
    kernel_list = [2,8,32,128,720,1440]

    dataroot = "./dataset/ETT-small/"
    name = "ETTh1"
    
    dt(os.path.join(dataroot, "ETTh1.csv"), os.path.join("datapre", "ETT-small", "ETTh1"), kernel_list)
    dt(os.path.join(dataroot, "ETTm1.csv"), os.path.join("datapre", "ETT-small", "ETTm1"), kernel_list)
    dt(os.path.join(dataroot, "ETTh2.csv"), os.path.join("datapre", "ETT-small", "ETTh2"), kernel_list)
    dt(os.path.join(dataroot, "ETTm2.csv"), os.path.join("datapre", "ETT-small", "ETTm2"), kernel_list)

    dataroot = "./dataset/"
    
    dt(os.path.join(dataroot, "electricity.csv"), os.path.join("datapre", "electricity"), kernel_list)
    dt(os.path.join(dataroot, "exchange_rate.csv"), os.path.join("datapre", "exchange_rate"), kernel_list)
    dt(os.path.join(dataroot, "traffic.csv"), os.path.join("datapre", "traffic"), kernel_list)
    dt(os.path.join(dataroot, "weather.csv"), os.path.join("datapre", "weather"), kernel_list)





    