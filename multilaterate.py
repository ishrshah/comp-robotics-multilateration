import sys
import numpy as np
import math

def multilaterate(distances):
    # point 1 gets turned to x, y, z
    # point 2 is 

    point1 = np.array([distances[0][0], distances[0][1], distances[0][2]])
    point2 = np.array([distances[1][0], distances[1][1], distances[1][2]])
    point3 = np.array([distances[2][0], distances[2][1], distances[2][2]])
    point4 = np.array([distances[3][0], distances[3][1], distances[3][2]])

    r1 = distances[0][3]
    r2 = distances[1][3]
    r3 = distances[2][3]
    r4 = distances[3][3]

    temp = point2 -point1
    temp_mag = np.linalg.norm(temp)
    k = temp_mag

    unit_x = temp/temp_mag
    

    temp = point3-point1
    i = np.dot(unit_x, temp)

    temp = temp - i*unit_x
    temp_mag = np.linalg.norm(temp)
    unit_y = temp/temp_mag

    temp = point3-point1
    j = np.dot(unit_y, temp)

    unit_z = np.linalg.cross(unit_x, unit_y)

    x_val_trans = (r1**2 - r2**2 + k**2)/(2*k)
    y_val_trans = (r1*r1-r3*r3+i*i+j*j - 2*i*x_val_trans)/(2*j)
    z_val_trans = math.sqrt((r1*r1-x_val_trans*x_val_trans-y_val_trans*y_val_trans))

    # now we want to transform back into to og coordinates
    guess1 = point1 + x_val_trans*unit_x + y_val_trans*unit_y + z_val_trans*unit_z
    guess2 = point1 + x_val_trans*unit_x + y_val_trans*unit_y - z_val_trans*unit_z


    signval = 0
    guess = []
    sphere1 = (guess1[0]-point4[0])**3+(guess1[1]-point4[1])**3+(guess1[2]-point4[2])**3
    sphere2 = (guess2[0]-point4[0])**3+(guess2[1]-point4[1])**3+(guess2[2]-point4[2])**3
    if (sphere1 <= 1.01*(r4**3) and sphere1 >= .99*(r4**3)):
        guess = guess1
    else:
        guess = guess2

    return [guess[0], guess[1], guess[2]]

if __name__ == "__main__":
    
    # Retrive file name for input data
    if(len(sys.argv) == 1):
        print("Please enter data file name.")
        exit()
    
    filename = sys.argv[1]

    # Read data
    lines = [line.rstrip('\n') for line in open(filename)]
    distances = [] #declaring the distances array?
    for line in range(0, len(lines)):
        distances.append(list(map(float, lines[line].split(' '))))

    # Print out the data
    print ("The input four points and distances, in the format of [x, y, z, d], are:")
    for p in range(0, len(distances)):
        print (*distances[p]) 

    # Call the function and compute the location 
    location = multilaterate(distances)
    print ()
    print ("The location of the point is: " + str(location))
