import statistics
from fractions import Fraction as F
from decimal import Decimal as D

############################ Averages and measures of central location ####################################  
 

# 1.mean
print("1.1 Mean:", statistics.mean([F(3, 4), F(1, 4), F(15, 7), F(-1, 7)]))
print("1.2 Mean:", statistics.mean([D("1.5"), D("8.25"), D("6.25"), D("0.5")]))

print("*******************************************************************************")


# 2.fmean
print("2.1 Fmean:", statistics.fmean([2.5, 8.5, 4.5, 5.5]))
grades = [10, 9.5, 9, 8.75]
weights = [0.1, 0.2, 0.2, 0.5]
print("2.2 Fmean:", statistics.fmean(grades, weights))

print("*******************************************************************************")


# 3.geometric_mean
print("3.1 Geometric Mean:", statistics.geometric_mean([2, 8, 16, 16]))
print("3.2 Geometric Mean:", statistics.geometric_mean([4, 4, 4, 4, 4]))

print("*******************************************************************************")


# 4.harmonic_mean
print("4.1 Harmonic Mean:", statistics.harmonic_mean([0.1, 0.9, 1, 4]))
print("4.2 Harmonic Mean:", statistics.harmonic_mean([4, 6], weights=[5, 8]))

print("*******************************************************************************")


# 5.median
print("5.1 Median:", statistics.median([10, 9, 17, 27]))
print("5.2 Median:", statistics.median([1, 2, 2]))

print("*******************************************************************************")


# 6.median_low
print("6.1 Median Low:", statistics.median_low(data = [2, 4, 6]))
print("6.2 Median Low:", statistics.median_low(data = [2, 4, 6, 8]))

print("*******************************************************************************")


# 7.median_high
print("7.1 Median High:", statistics.median_high(data = [2, 4, 6]))
print("7.2 Median High:", statistics.median_high(data = [2, 4, 6, 8]))

print("*******************************************************************************")


# 8.median_grouped
print("8.1 Median Grouped:", statistics.median_grouped([21, 25, 25, 24]))
print("8.2 Median Grouped:", statistics.median_grouped([1, 1, 1, 2, 3, 4, 4, 5, 6, 6]))
print("8.3 Median Grouped:", statistics.median_grouped([2, 4, 4, 6, 8], interval=1))
print("8.4 Median Grouped:", statistics.median_grouped([2, 4, 4, 6, 8], interval=2))

print("*******************************************************************************")


# 9.mode
print("9.1 Mode:", statistics.mode([0, 0, 1, 4, 4, 4, 7, 8]))
print("9.2 Mode:", statistics.mode(["banana", "banana", "apple", 
                                    "banana", "apple", "orange", "apple"]))

print("*******************************************************************************")


# 10.multimode
print("10.1 Multimode:", statistics.multimode([4, 2, 2, 3, 4, 4, 4, 9]))
print("10.2 Multimode:", statistics.multimode('ffffffkkkkkklllllpppp'))
print("10.3 Multimode:", statistics.multimode(''))

print("*******************************************************************************")


# 11.quantiles
data = [56, 92, 78, 104, 67, 89, 91, 102, 110, 76, 98, 85,
        113, 99, 87, 79, 105, 72, 94, 88, 101, 69, 83, 97,
        115, 82, 108, 90, 77, 103, 68, 86, 100, 81, 73, 95,
        71, 107, 74, 84, 93, 106, 70, 96, 75, 109, 80, 91]
print("11. Quantiles:", [round(q, 1) for q in statistics.quantiles(data, n=10)])

print("*******************************************************************************")


############################ Measures of spread ####################################


# 1.pstdev
print("1. Population Standard Deviation:", statistics.pstdev([0, 6, 4, 10.5, 9]))

print("*******************************************************************************")


# 2.pvariance
data = [1.5, 3, 5.5, 9, 5]
print("2.1 Population Variance:", statistics.pvariance(data))
mu = statistics.mean(data)
print("2.2 Population Variance:", statistics.pvariance(data))
print("2.3 Population Variance:", statistics.mean([D("1.5"), D("8.25"), 
                                                    D("6.25"), D("0.5")]))
print("2.4 Population Variance:", statistics.mean([F(3, 4), F(1, 4), 
                                                    F(15, 7), F(-1, 7)]))

print("*******************************************************************************")


# 3.stdev
print("3. Sample Standard Deviation:", statistics.stdev([1.5, 9, 7, 5, 5]))

print("*******************************************************************************")


# 4.variance
from fractions import Fraction as F
from decimal import Decimal as D
data = [0, 1, 25, 6, 0.5, 15, 3]
print("4.1 Sample Variance:", statistics.stdev(data))
m = statistics.mean(data)
print("4.2 Sample Variance:", statistics.stdev(data,m))
print("4.3 Sample Variance:", statistics.stdev([D("1.5"), D("3.25"), 
                                                 D("10.25"), D("3.5"), D("6.75")]))
print("4.4 Sample Variance:", statistics.stdev([F(1, 3), F(4, 5), F(8, 9)]))

print("*******************************************************************************")

############################ Statistics for relations between two inputs ####################################  


# 1.covariance   
data1 = [3, 4, 5, 6, 7, 8, 9, 10, 11]
data2 = [2, 4, 6, 2, 4, 6, 2, 4, 6]
data3 = [11, 10, 9, 8, 7, 6, 5, 4, 4]
print("1.1 Covariance:", statistics.covariance(data1, data2))
print("1.2 Covariance:", statistics.covariance(data1, data3))
print("1.3 Covariance:", statistics.covariance(data3, data2))

print("*******************************************************************************")


# 2. correlation
data1 = [5, 6, 7, 8, 9]
data2 = [5, 4, 3, 2, 1]
correlation_pearson = statistics.correlation(data1, data2)
print("2.1 Pearson Correlation:", correlation_pearson)

print("*******************************************************************************")


# 3.linear_regression
year = [1976, 1978, 1980, 1989, 1990]
films_total = [5, 3, 4, 2, 6]
slope, intercept = statistics.linear_regression(year, films_total)
print("3. Slope:",slope,",", "Intercept:", intercept)
print("y = slope * x + intercept. y = ", round(slope * 2019 + intercept))

print("*******************************************************************************")








