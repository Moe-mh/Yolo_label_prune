import os
from itertools import count

labels=[2,1]
dir= os.listdir('/labels')
for i in dir:
    input=f'/labels/{i}'
    output=f'/updated_labels/{i}'

    with open(input,'r') as infile, open(output,'w') as outfile:

        for line in infile:

            comp=line.strip().split()
            if comp[0]=='1':
                outfile.write(line)
            else:
                new_line=['0']
                new_line.append(comp[1:])

                new_line[1]=" ".join(new_line[1])
                new_line=" ".join((new_line))
                new_line+='\n'
                #print(new_line)
                outfile.write(new_line)

                break

