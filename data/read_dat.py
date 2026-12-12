import pandas as pd
galaxies = pd.read_csv("Galaxy Sample.dat", sep=" ", usecols=['Galaxy'])
for galaxy in galaxies['Galaxy']:
    filename = galaxy+"_rotmod.dat"
    filepath = "Rotmod_LTG/"+filename
    outputfile = galaxy+"_rotmod.dat"
    with open(filepath,'r') as inf, open(outputfile, 'w') as ouf:
        for i, line in enumerate(inf):
            if i==0 or i==2:
                continue
            if i==1:
                line=line[2:]
            data = ' '.join(line.split())
            ouf.write(data + '\n')