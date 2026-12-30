
def calculate_brightness(img):
    if len(img)==0 or len(img[0])==0:
        return -1
    sum=0
    for i in range(len(img)):
        if len(img[i]) != len(img[0]):
            return -1
        for j in range(len(img[0])):
            if ((img[i][j]<0)or(img[i][j]>255)):
                return -1
            sum+=img[i][j]
 

    return round(sum/ (len(img) * len(img[0])), 2)