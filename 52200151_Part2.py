import cv2 
import numpy as np 
import matplotlib.pyplot as mplpl 

def histogramqualization(imgNo1):
    hsg = np.zeros(256, dtype=int)
    height, width = imgNo1.shape[:2]
    for i in range(height):
        for j in range(width):
            pxvl = imgNo1[i, j]
            hsg[pxvl] += 1
    cmltHsg00 = np.zeros(256, dtype=int)
    cmltHsg00[0] = hsg[0]
    for i in range(1, 256):
        cmltHsg00[i] = cmltHsg00[i-1] + hsg[i]
    nmlztHsg = cmltHsg00 / (height * width)
    mpTbleX01 = np.round(nmlztHsg * 255).astype(int)
    imgCanBan001 = np.zeros_like(imgNo1)
    for i in range(height):
        for j in range(width):
            pxvl = imgNo1[i, j]
            imgCanBan001[i, j] = mpTbleX01[pxvl]
    return imgCanBan001

def showHistogramEqualization(imgCanBan001):
    mplpl.subplot(2,2,1)
    mplpl.imshow(iImg01, cmap = 'gray')
    mplpl.title("Org_Image")
    mplpl.subplot(2,2,2)
    mplpl.imshow(imgCanBan001, cmap = 'gray')
    mplpl.title("Equal_image")
    mplpl.subplot(2,2,3)
    mplpl.hist(iImg01.ravel(), 256, [0, 256])
    mplpl.title("Org_Chart")
    mplpl.subplot(2,2,4)
    mplpl.hist(imgCanBan001.ravel(), 256, [0, 256])
    mplpl.title("Equal_Chart")
    mplpl.show()

def histogramMatching(imgRS0, imgTG0):
    sH01 = np.zeros(256)
    tgH01 = np.zeros(256)
    for i in range(imgRS0.shape[0]):
        for j in range(imgRS0.shape[1]):
            sH01[imgRS0[i, j]] += 1
    for i in range(imgTG0.shape[0]):
        for j in range(imgTG0.shape[1]):
            tgH01[imgTG0[i, j]] += 1
    sH01 /= imgRS0.size
    tgH01 /= imgTG0.size
    cdefR01 = np.zeros(256)
    cdfTG01 = np.zeros(256)
    cdefR01[0] = sH01[0]
    cdfTG01[0] = tgH01[0]
    for i in range(1, 256):
        cdefR01[i] = cdefR01[i-1] + sH01[i]
        cdfTG01[i] = cdfTG01[i-1] + tgH01[i]
    mpTB1 = np.zeros(256, dtype=np.uint8)
    for i in range(256):
        j = 255
        j = np.clip(j, 0, 255)
        while j >= 0 and cdfTG01[j] > cdefR01[i]:
            j -= 1
        mpTB1[i] = j
    mchImg007 = np.zeros_like(imgRS0)
    for i in range(imgRS0.shape[0]):
        for j in range(imgRS0.shape[1]):
            mchImg007[i, j] = mpTB1[imgRS0[i, j]]
    return mchImg007

def showHistogramMatching(m00):
    mplpl.subplot(2,3,1)
    mplpl.imshow(iImg00, cmap = 'gray')
    mplpl.title("Org_Image")
    mplpl.subplot(2,3,2)
    mplpl.imshow(imgTG0, cmap = 'gray')
    mplpl.title("Tar_Image")
    mplpl.subplot(2,3,3)
    mplpl.imshow(m00, cmap = 'gray')
    mplpl.title("Match_Image")
    mplpl.subplot(2,3,4)
    mplpl.hist(iImg00.ravel(), bins = 256, range = [0, 256])
    mplpl.title("Org_Chart")
    mplpl.subplot(2,3,5)
    mplpl.hist(imgTG0.ravel(), bins = 256, range = [0, 256])
    mplpl.title("Tar_Chart")
    mplpl.subplot(2,3,6)
    mplpl.hist(m00.ravel(), bins = 256, range = [0, 256])
    mplpl.title("Match_Chart")
    mplpl.show()


# Chạy phần Histogram Equalization
iImg01 = cv2.imread('mo_dom_dom_toi.jpg', 0)
imgCanBan001 = histogramqualization(iImg01)
showHistogramEqualization(imgCanBan001)


# Chạy phần Histogram Matching
iImg00 = cv2.imread('mo_dom_dom_toi.jpg', 0)  
imgTG0 = cv2.imread('sa_mac_sang.jpg', 0)
m00 = histogramMatching(iImg00, imgTG0)
showHistogramMatching(m00)



    
    
    
