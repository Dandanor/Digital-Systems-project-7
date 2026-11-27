class CodeWriter:
    def __init__(self,file_path, file_name):
        self.file = open(file_path, "w")
        self.file_name = file_name
        self.label_counter = 0

    def writeArithmetic(self,command):
        match command:
            case "add":
                self.file.write("@SP\nAM=M-1\nD=M\nA=A-1\nM=M+D\n")
            case "sub":
                self.file.write("@SP\nAM=M-1\nD=M\nA=A-1\nM=M-D\n")
            case "and":
                self.file.write("@SP\nAM=M-1\nD=M\nA=A-1\nM=M&D\n")
            case "or":
                self.file.write("@SP\nAM=M-1\nD=M\nA=A-1\nM=M|D\n")
            case "neg":
                self.file.write("@SP\nA=M-1\nM=-M\n")
            case "not":
                self.file.write("@SP\nA=M-1\nM=!M\n")
            case "eq": 
                self.file.write(f"@SP\nAM=M-1\nD=M\nA=A-1\nD=M-D\n@TRUE{self.label_counter}\nD;JEQ\n@SP\nA=M-1\nM=0\n@END{self.label_counter}\n0;JMP\n(TRUE{self.label_counter})\n@SP\nA=M-1\nM=-1\n(END{self.label_counter})\n")
                self.label_counter+=1
            case "lt":
                self.file.write(f"@SP\nAM=M-1\nD=M\nA=A-1\nD=M-D\n@TRUE{self.label_counter}\nD;JLT\n@SP\nA=M-1\nM=0\n@END{self.label_counter}\n0;JMP\n(TRUE{self.label_counter})\n@SP\nA=M-1\nM=-1\n(END{self.label_counter})\n")
                self.label_counter+=1
            case "gt":
                self.file.write(f"@SP\nAM=M-1\nD=M\nA=A-1\nD=M-D\n@TRUE{self.label_counter}\nD;JGT\n@SP\nA=M-1\nM=0\n@END{self.label_counter}\n0;JMP\n(TRUE{self.label_counter})\n@SP\nA=M-1\nM=-1\n(END{self.label_counter})\n")
                self.label_counter+=1
    def writePushPop(self,command,segment,index):
        pass