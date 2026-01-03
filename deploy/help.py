import joblib 

def load_model(modelnum):
    if modelnum==0:
        return joblib.load('deploy\model_LR')
    elif modelnum == 1:
        return joblib.load('deploy\Model_dt')
    else:
        return joblib.load('deploy\Model_svm')


def load_lables():
    return joblib.load('deploy\lables')

    

le=load_lables()
def predict(modelnum ,val_1,val_2,val_3,val_4,val_5,val_6,val_7,val_8,val_9,val_10,val_11,val_12,val_13,val_14,val_15):
    c=load_model(modelnum)
    return le.classes_[c.predict(([[val_1,val_2,val_3,val_4,val_5,val_6,val_7,val_8,val_9,val_10,val_11,val_12,val_13,val_14,val_15]]))[0]]

