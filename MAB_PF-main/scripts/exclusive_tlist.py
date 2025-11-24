# Open the first file
with open('../experiments/MICRO21_1C.tlist') as f1:
    # Read the contents of the file into a set
    file1_contents = {line.strip() for line in f1.readlines()}

# Open the second file
with open('../experiments/ALL_SPEC.tlist') as f2:
    # Read the contents of the file into a list
    file2_contents = [line.strip() for line in f2.readlines()]
print(file1_contents)
# Open the output file for writing
with open('../experiments/uneval_SPEC.tlist', 'w') as outfile:
    # Loop through each line in file2
    i = 0
    while i < len(file2_contents):
        line = file2_contents[i]
        # If the line doesn't contain a name, write it to the output file
        if not line.startswith('NAME='):
            outfile.write(line + '\n')
            i += 1
        else:
            # Extract the name from the line
            # name = line.split('=', 1)[1].strip()
            # print(name)
            name=line
            print(name)
            # If the name doesn't appear in file1, write the block to the output file
            if name not in file1_contents:
                print("no")
                # Loop through the block of text until we reach the end of the block (i.e. a blank line)
                while i < len(file2_contents) and file2_contents[i].strip() != '':
                    outfile.write(file2_contents[i] + '\n')
                    i += 1
                # Skip the blank line
                outfile.write('\n')
                i += 1
            # Otherwise, skip the entire block of text
            else:
                print("yes")
                while i < len(file2_contents) and file2_contents[i].strip() != '':
                    i += 1
                i += 1
