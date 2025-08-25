model_name=PaiFilter
# 定义log文件路径
log_file="/root/analysis/FilterNet/scripts/PaiFilter/ETTh1.log"
# 确保日志文件所在目录存在
mkdir -p $(dirname $log_file)
# 清空之前的log文件
> $log_file

for data_kind in 2_seasonal.csv 8_seasonal.csv 32_seasonal.csv 128_seasonal.csv \
                 720_seasonal.csv 1440_seasonal.csv trend.csv

# 不同的频率
do
  for seq_len in 96 336  # 不同的输入
  do
    python -u FilterNet/run.py \
      --task_name long_term_forecast \
      --is_training 1 \
      --root_path datapre/ETT-small/ETTh1/ \
      --data_path $data_kind \
      --model_id ETTh1_${model_name}_${data_kind}_${seq_len}_96 \
      --model $model_name \
      --data ETTh1 \
      --features M \
      --enc_in 7 \
      --seq_len ${seq_len} \
      --pred_len 96 \
      --hidden_size 256 \
      --train_epochs 15 \
      --batch_size 32 \
      --patience 5 \
      --learning_rate 0.0001 \
      --des 'Exp' \
      --itr 1 2>&1 | tee -a $log_file

  done

done

for data_kind in 2_seasonal.csv 8_seasonal.csv 32_seasonal.csv 128_seasonal.csv \
                 720_seasonal.csv 1440_seasonal.csv trend.csv
# 不同的频率
do
  for seq_len in 96 720  # 不同的输入
  do
    python -u FilterNet/run.py \
      --task_name long_term_forecast \
      --is_training 1 \
      --root_path datapre/ETT-small/ETTh1/ \
      --data_path $data_kind \
      --model_id ETTh1_${model_name}_${data_kind}_${seq_len}_192 \
      --model $model_name \
      --data ETTh1 \
      --features M \
      --enc_in 7 \
      --seq_len ${seq_len} \
      --pred_len 192 \
      --hidden_size 256 \
      --train_epochs 15 \
      --batch_size 32 \
      --patience 5 \
      --learning_rate 0.01 \
      --des 'Exp' \
      --itr 1 >> $log_file 2>&1

  done

done

for data_kind in 2_seasonal.csv 8_seasonal.csv 32_seasonal.csv 128_seasonal.csv \
                 720_seasonal.csv 1440_seasonal.csv trend.csv
# 不同的频率
do
  for seq_len in 96 720  # 不同的输入
  do
    python -u FilterNet/run.py \
      --task_name long_term_forecast \
      --is_training 1 \
      --root_path datapre/ETT-small/ETTh1/ \
      --data_path $data_kind \
      --model_id ETTh1_${model_name}_${data_kind}_${seq_len}_336 \
      --model $model_name \
      --data ETTh1 \
      --features M \
      --enc_in 7 \
      --seq_len ${seq_len} \
      --pred_len 336 \
      --hidden_size 256 \
      --train_epochs 15 \
      --batch_size 32 \
      --patience 5 \
      --learning_rate 0.01 \
      --des 'Exp' \
      --itr 1 >> $log_file 2>&1

  done

done

for data_kind in 2_seasonal.csv 8_seasonal.csv 32_seasonal.csv 128_seasonal.csv \
                 720_seasonal.csv 1440_seasonal.csv trend.csv
# 不同的频率
do
  for seq_len in 96 720  # 不同的输入
  do
    python -u FilterNet/run.py \
      --task_name long_term_forecast \
      --is_training 1 \
      --root_path datapre/ETT-small/ETTh1/ \
      --data_path $data_kind \
      --model_id ETTh1_${model_name}_${data_kind}_${seq_len}_720 \
      --model $model_name \
      --data ETTh1 \
      --features M \
      --enc_in 7 \
      --seq_len ${seq_len} \
      --pred_len 720 \
      --hidden_size 256 \
      --train_epochs 15 \
      --batch_size 32 \
      --patience 5 \
      --learning_rate 0.01 \
      --des 'Exp' \
      --itr 1 2>&1 | tee -a $log_file

  done

done


