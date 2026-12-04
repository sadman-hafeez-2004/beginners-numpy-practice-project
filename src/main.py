import numpy as np

data = np.genfromtxt(
    "../data/weather.csv",
    delimiter=",",
    skip_header=1,
    usecols=(1,2,3,4)
)

days = np.arange(1, len(data) + 1)

precipitation = data[:,0]
temp_max = data[:,1]
temp_min = data[:,2]
wind = data[:,3]
temp_range = temp_max - temp_min
