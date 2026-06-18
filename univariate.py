class univariate():
    
    def quanqual(dataset):
        quan=[]
        qual=[]
        for i in dataset.columns:
            if (dataset[i].dtypes=="O"):
                #print("qual")
                qual.append(i)
            else:
                #print("quan")
                quan.append(i)
        return quan,qual