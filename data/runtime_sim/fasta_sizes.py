import os
import glob

genome_n = [5, 20, 40, 60, 80, 100]

os.system('mkdir ~/fasta_varying_sizes')

for n in genome_n:
    command = 'iss generate --ncbi viruses -U '+ n +' --model miseq --output ~/fasta_varying_sizes/iss_'+str(n)+'_genome'
    os.system(command)
