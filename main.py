from cleaner import clean_heartrate_data
from stats import average, median, range

def run(file: str):
    """
    Main pipeline: reads a file, cleans the data, and prints summary statistics.
    """
    rawdata = []
    # open the file and load every line into a list
    file_object = open(file)
    for line in file_object:
        rawdata.append(line.strip())    # strip() drops any extra whitespace or newline characters
    file_object.close()

    # separate the good data from the bad
    cleaned, skipped = clean_heartrate_data(rawdata)

    # run each stat function on the cleaned heart rate values
    avg = average(cleaned)
    med = median(cleaned)
    ran = range(cleaned)

    # show how much of the data survived cleaning
    print(f" File: {file}")
    print(f" Total rows: {len(rawdata)}")           # everything that was in the file
    print(f" Valid rows: {len(cleaned)}")        # rows that were usable numbers
    print(f" Skipped rows: {len(skipped)}")      # rows that got filtered out

    # display the final descriptive statistics
    print(f" Average: {avg}")
    print(f" Median: {med}")
    print(f" Range: {ran}")

if __name__ == "__main__":
    run("data/phase0.txt")
    run("data/phase1.txt")
    run("data/phase2.txt")
    run("data/phase3.txt")