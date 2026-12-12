header = "Galaxy T D e_D f_D Inc e_Inc L e_L Reff SBeff Rdisk SBdisk MHI RHI Vflat e_Vflat Q Ref"
with open('SPARC_Lelli2016c.mrt','r') as inf, open('Galaxy Sample.dat', 'w') as ouf:
    lines = inf.readlines()
    data_lines = lines[98:]
    ouf.write(header + "\n")
    for line in data_lines:
        data = ' '.join(line.split())
        ouf.write(data + '\n')