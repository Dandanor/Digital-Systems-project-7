class CodeWriter:
    def __init__(self,file_path, file_name):
        self.file = open(file_path, "w")
        self.file_name = file_name
        self.label_counter = 0

    def writeArithmetic(self,command):
        match command:
            case "add":
                self.file.write("@SP\nAM=M-1\nD=M\nA=A-1\nM=D+M\n")
            case "sub":
                self.file.write("@SP\nAM=M-1\nD=M\nA=A-1\nM=M-D\n")
            case "and":
                self.file.write("@SP\nAM=M-1\nD=M\nA=A-1\nM=D&M\n")
            case "or":
                self.file.write("@SP\nAM=M-1\nD=M\nA=A-1\nM=D|M\n")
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
        if command == "C_PUSH":
            match segment:
                case "constant":
                    self.file.write(f"@{index}\nD=A\n@SP\nA=M\nM=D\n@SP\nM=M+1\n")
                case "local" | "argument" | "this" | "that":
                    match segment: #give each segment the correct asm symbol
                        case "local": symbol = "LCL"
                        case "argument": symbol = "ARG"
                        case "this": symbol = "THIS"
                        case "that": symbol = "THAT"
                    self.file.write(f"@{index}\nD=A\n@{symbol}\nA=D+M\nD=M\n@SP\nA=M\nM=D\n@SP\nM=M+1\n")
                case "static":
                    name = f"{self.file_name}.{index}"
                    self.file.write(f"@{name}\nD=M\n@SP\nA=M\nM=D\n@SP\nM=M+1\n")
                case "temp":
                    self.file.write(f"@5\nD=A\n@{index}\nA=D+A\nD=M\n@SP\nA=M\nM=D\n@SP\nM=M+1\n")
                case "pointer":
                    self.file.write(f"@{index}\nD=A\n@THIS\nA=D+A\nD=M\n@SP\nA=M\nM=D\n@SP\nM=M+1\n")
        else: #C_POP
            match segment:
                case "local" | "argument" | "this" | "that":
                    match segment: #give each segment the correct asm symbol
                        case "local": symbol = "LCL"
                        case "argument": symbol = "ARG"
                        case "this": symbol = "THIS"
                        case "that": symbol = "THAT"
                    self.file.write(f"@{index}\nD=A\n@{symbol}\nD=D+M\n@R13\nM=D\n@SP\nA=M-1\nD=M\n@R13\nA=M\nM=D\n@SP\nM=M-1\n")
                case "static":
                    name = f"{self.file_name}.{index}"
                    self.file.write(f"@SP\nA=M-1\nD=M\n@{name}\nM=D\n@SP\nM=M-1\n")
                case "temp":
                    address = 5+index
                    self.file.write(f"@SP\nA=M-1\nD=M\n@{address}\nM=D\n@SP\nM=M-1\n")
                case "pointer":
                    address = 3 + index
                    self.file.write(f"@SP\nA=M-1\nD=M\n@{address}\nM=D\n@SP\nM=M-1\n")

    def close(self):
        self.file.close()