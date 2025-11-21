#PROBLEM 2 - PART 2 - FASTA CLASS

class FastaFile:

    # constructor - only attribute is string containing a file name
    def __init__(self, file):
        self._file = file

    # getter for file name
    @property
    def file(self):
        return self._file
    
    # method to get DNASequence records out from a fasta file
    # yields so we can iterate all the way over the file
    # and return a DNASequence for every pair of lines
    def get_seq_record(self):
        with open(self.file) as filehandle:
            for line in filehandle:
                if line.startswith('>'):
                    id = line.rstrip().lstrip('>')
                    seq = filehandle.readline().rstrip()
                yield DNASequence(id, seq)