#create a superclass:
class Sequence:
    def __init__(self,id,seq):
        self._id = id
        self.seq = seq
    
    @property
    def id(self):
        return self._id 
    
    @property
    def seq(self):
        return self._seq
    
    @seq.setter
    def seq(self,value):
        self._seq = value

    


# create the DNASequence class
class DNASequence(Sequence):
    # constructor
    def __init__(self, id, seq):
        super().__init__(id, seq)

    # gc content method
    def calc_gc_content(self, dp=2):
        c_count = self.seq.count('C')
        g_count = self.seq.count('G')
        gc_content = (c_count + g_count) / len(self.seq)
        return round(gc_content * 100, dp)  # Multiply by 100 to return percentage

    # translate method
    def translate_seq(self):
        # create a codon table
        bases = "TCAG"  # DNA bases (uppercase for consistency)
        codons = [a + b + c for a in bases for b in bases for c in bases]  # 64 codons
        amino_acids = 'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG'
        codon_table = dict(zip(codons, amino_acids))

        protein = ''
        # Loop through the sequence in steps of 3 to get full codons
        for start in range(0, len(self.seq) - 2, 3):  # Process triplets (3 bases)
            codon = self.seq[start:start + 3]
            if len(codon) == 3:  # Only process if the codon is 3 nucleotides long
                aa = codon_table.get(codon, '*')  # Use '*' for unknown codons or stop codons
                protein += aa
        return protein

    # method to return a fasta string
    def create_fasta(self):
        fasta = f'>{self.id}\n{self.seq}\n'
        return fasta

    # custom string representation to include GC content and protein sequence
    def __str__(self):
        gc_content = self.calc_gc_content()  # Get the GC content
        protein = self.translate_seq()       # Get the translated protein sequence
        return f'GC CONTENT: {gc_content}% / Protein: {protein}'

# make the Protein Sequence class
class ProteinSequence(Sequence):

    # constructor
    def __init__(self, id, seq,description='BURNLEY'):
        super().__init__(id,seq)
        self._description = description

    @property
    def id(self):
        return self._description

    # method to calculate proportion of residues that are hydrophobic
    def calc_hydrophobic(self, dp=2):
        aa_list = ['A', 'I', 'L', 'M', 'F', 'W', 'Y', 'V']
        count = 0
        for base in self.seq:
            if base in aa_list:
                count += 1
        hydrophobic = count / len(self.seq)
        return(round(hydrophobic,dp))
    
    # method to return a fasta string
    def create_fasta(self):
        fasta = f'>{self.id}\n{self.seq}\n'
        return fasta

#
