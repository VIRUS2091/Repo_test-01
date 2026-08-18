import numpy as n
import matplotlib.pyplot as m

vec_a = n.array([1,1])
vec_b = n.array([-1,1])

vec_sum = vec_a + vec_b
vec_dif = vec_a - vec_b
vec_tim = vec_a * 0.5

print(vec_a)
print(vec_b)
print(vec_sum)
print(vec_dif)

m.quiver(0,0,vec_a[0],vec_a[1],
        angles = 'xy',scale_units = 'xy',
        scale = 1,color = 'red',label = 'a')

m.quiver(0,0,vec_b[0],vec_b[1],
        angles = 'xy',scale_units = 'xy',
        scale = 1,color = 'blue',label = 'b')

m.quiver(0,0,vec_sum[0],vec_sum[1],
        angles = 'xy',scale_units = 'xy',
        scale = 1,color = 'lime',label = 'a+b')

m.quiver(0,0,vec_dif[0],vec_dif[1],
        angles = 'xy',scale_units = 'xy',
        scale = 1,color = 'violet',label = 'a-b')

m.quiver(0,0,vec_tim[0],vec_tim[1],
        angles = 'xy',scale_units = 'xy',
        scale = 1,color = 'yellow',label = '0.5a')

m.title('Vector Samples')

m.xticks(n.arange(-2, 3, 1))  

m.yticks(n.arange(0, 4, 1)) 

m.figure(figsize = (5,5))

m.show()