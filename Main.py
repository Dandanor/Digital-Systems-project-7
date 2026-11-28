import sys
from Parser import Parser
from CodeWriter import CodeWriter
import os
def main():
    input_path = sys.argv[1]
    base = os.path.basename(input_path) #get xxx.vm
    file_name = os.path.splitext(base)[0] #get xxx
    output_path = os.path.splitext(input_path)[0] + ".asm" #path ... .asm
    
    parser = Parser(input_path)
    code_writer = CodeWriter(output_path,file_name)

    while(parser.hasMoreLines()):
        parser.advance()
        if parser.commandType() == "C_ARITHMETIC":
            arg1 = parser.arg1()
            code_writer.writeArithmetic(arg1)
        elif parser.commandType() in ("C_POP","C_PUSH"):
            segment = parser.arg1()
            index = parser.arg2()
            code_writer.writePushPop(parser.commandType(),segment,index)

    parser.close()
    code_writer.close()

if __name__ == "__main__":
    main()



    