def file_filter(input_file, output_file, filter_function):
    with open(input_file, "r") as infile, open(output_file, "w") as outfile:
        for line in infile:
            clean_line = line.rstrip("\n")
            if filter_function(clean_line):
                outfile.write(clean_line + "\n")