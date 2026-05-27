# TRKT++: Weakly Supervised Dynamic Scene Graph Generation with Temporal-enhanced Relation-aware Knowledge Transferring


> By Yang Liu, Zhu Xu, Qingchao Chen, Yuxin Peng
> 
## Installation
Following PLA/env.yaml to construct the virtual environment.

## Dataset
### Data preperation
1. For object detection results, we use pre-trained object detector [VinVL](https://github.com/pzzhang/VinVL), you can follow steps in our baseline [PLA](https://github.com/zjucsq/PLA/tree/master) to generate them on your own, or directly use our pre-processed detection results in step 3 below.

2. For dataset, download from [Action Genome](https://github.com/JingweiJ/ActionGenome).

3. Download necessary weakly-supervised annotation files and pre-trained weight (stored in Google Drive:[Link](https://drive.google.com/drive/folders/1hYWN2fudYM3WPzzeoltFfG05_xG1ltbi?usp=sharing) or in Baidu Cloud:[Link](https://pan.baidu.com/s/1_b9CM8omaNwXUQsNTIfA5Q) with password 1234)), the final data structure should be like

```
| -- data
     | -- action-genome
           | -- frames    
           | -- videos    
           | -- annotations 
           | -- AG_detection_results_refine 
| -- refine
      | -- output # pre-trained relation aware transformer weight
             |--checkpoint.pth
| -- PLA
      | -- models # pre-trained scene graphe generation weight
             |--model.tar
| -- RAFT
      
```

## Training

### Step1. Relation Model Training
```
cd refine
python scripts/train.py 
```
### Step2. DSGG Training
```
cd PLA
python train.py --cfg configs/oneframe.yml # after this line training, select the best oneframe ckpt as the model_path parameter in oneframe.yml for next line training
python train.py --cfg configs/final.yml # for video SGG model
```

## Evaluation

### Object Detection Performance on Relation-Aware Transformer(TRKT) Model
```
cd refine
python scripts/evaluate.py # evaluate the performance of object detection
```
| Model  | AP@1 |AP@10|AR@1 | AR@10|Weight|
| --- | ----------- |----- |----- |----- |----- |
|PLA(baseline)    | 11.4 |11.6 |33.3 |37.6| -|
| Ours  | 25.3| 28.3| 32.1| 47.4|Google Drive: [weight](https://drive.google.com/file/d/12UOio_ik7s_u9VNaDDwX4rff6kV3BRTZ/view?usp=sharing)    Baidu Cloud: [weight](https://pan.baidu.com/s/11y79PFA7RoULOfT_OxR3-A) password 1234|

### Scene Graph Generation Performance on DSGG(PLA) Model
```
cd PLA
python test.py --cfg configs/final.yml # for final scene graph generation performance evaluation
```
| Model  | W/R@10|W/R@20|W/R@50|N/R@10|N/R@20|N/R@50|weight|
| --- | ----------- |----- |----- |----- |----- |----- |----- |
|PLA(baseline)    | 14.32|20.42|25.43|14.78|21.72|30.87|-|
| Ours  | 19.10 |25.08 |31.08| 20.26| 27.70| 38.18|Google Drive : [weight](https://drive.google.com/file/d/1I6i9uCnuhaPfd--gUXJmgZfUhtFYolxD/view?usp=sharing)    Baidu Cloud: [weight](https://pan.baidu.com/s/1ES3J0s2L0EKb45iPuPs6-A) password 1234|

