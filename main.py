#!/usr/bin/env python3
from bioseq.calculation.SeqCal import *
from bioseq.pattern.SeqPattern import *
from bioseq.seqMan.dnaconvert import *

def argparserLocal():
    from argparse import ArgumentParser
    '''Argument parser for the commands'''
    parser = ArgumentParser(prog='myseq', description='Work with sequence')

    subparsers = parser.add_subparsers(
        title='commands', description='Please choose command below:',
        dest='command'
    )
    subparsers.required = True

    cgc_command = subparsers.add_parser('gcContent', help='Calculate GC content')
    cgc_command.add_argument("-s", "--seq", type=str, default=None,
                             help="Provide sequence")

    count_command = subparsers.add_parser('countBases', help='Count number of each base')
    count_command.add_argument("-s", "--seq", type=str, default=None,
                             help="Provide sequence")
    count_command.add_argument("-r", "--revcomp", action="store_true",
                             help="Convet DNA to reverse-complementary")
    
    enzTargetsScan_command = subparsers.add_parser('enzTargetsScan', help='finding restric enz. target site')
    enzTargetsScan_command.add_argument("-s", "--seq", type=str, default=None,
                             help="Provide sequence")
    enzTargetsScan_command.add_argument("-e", "--enz", type=str, default=None,
                             help="Enzyme name")  
    enzTargetsScan_command.add_argument("-r", "--revcomp", action="store_true",
                             help="Convet DNA to reverse-complementary")
    
    transcription_command = subparsers.add_parser('transcription', help='Convert DNA to RNA')
    transcription_command.add_argument("-s", "--seq", type=str, default=None,
                             help="Provide sequence")
    transcription_command.add_argument("-r", "--revcomp", action="store_true",
                             help="Convet DNA to reverse-complementary")
    
    translation_command = subparsers.add_parser('translation', help='Translate DNA to Protein')
    translation_command.add_argument("-s", "--seq", type=str, default=None, 
                             help="Provide sequence")       
    translation_command.add_argument("-r", "--revcomp", action="store_true",
                             help="Convet DNA to reverse-complementary")
    
    cgcserch_command = subparsers.add_parser('cpgScan', help='Search for CpG sequence')
    cgcserch_command.add_argument("-s", "--seq", type=str, default=None,
                             help="Provide sequence")


    # parser.print_help()
    return parser

def test():
    # Input
    parser = argparserLocal()
    args = parser.parse_args(["cpgScan","-s SEQ","ATCGCT"])
    print("Input",args.seq,"\ncpgScan =", cpgSearch(args.seq) )    
    
def main():
    parser = argparserLocal()
    args = parser.parse_args()

    if args.seq == None:
        print("------\nError: You do not provide -s or --seq\n------\n")
    else:
        seq = args.seq.upper()
    
    # Input
    # seq = 'ATGGGccGTAGAATTCTTGCaaGCCCGT'
    if getattr(args, 'revcomp', False) is True:
        seq = reverseComplementSeq(seq)
    
    if args.command == 'gcContent':
        if args.seq == None:
            exit(parser.parse_args(['gcContent','-h']))
        print("Input",args.seq,"\nGC content =", gcContent(seq) )

    elif args.command == 'countBases':
        if args.seq == None:
            exit(parser.parse_args(['countBases','-h']))
        print("Input",args.seq,"\ncountBases =", countBasesDict(seq) )

    elif args.command == 'enzTargetsScan':
        if args.seq == None or args.enz == None:
            exit(parser.parse_args(['enzTargetsScan','-h']))
        print("Input",args.seq,"\nenzTargetsScan =", enzTargetsScan(seq, args.enz) )


    elif args.command == 'transcription':
        if args.seq == None:
            exit(parser.parse_args(['transcription','-h']))
        print("Input",args.seq,"\nTranscription =", dna2rna(seq) )

    elif args.command == 'translation':
        if args.seq == None:
            exit(parser.parse_args(['translation','-h']))
        print("Input",args.seq,"\nTranslation =", dna2protein(seq) )
        
    elif args.command == 'cpgScan':
        if args.seq == None:
            exit(parser.parse_args(['cpgScan','-h']))
        print("Input",args.seq,"\ncpgScan =", cpgSearch(seq) )    


# print(__name__)
if __name__ == "__main__":
    # test()
    main() 

