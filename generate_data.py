import random

def create_large_file(filename, size_in_mb):
    words = ["cloud", "computing", "parallel", "mpi", "python", "project", 
             "university", "data", "processing", "network", "latency", "throughput", "sufyan"]
    
    print(f"Generating {size_in_mb}MB file...")
    
    with open(filename, "w") as f:
        # Roughly estimating iterations to match size
        for _ in range(size_in_mb * 10000): 
            line = " ".join(random.choices(words, k=15))
            f.write(line + "\n")
            
    print(f"File '{filename}' created successfully.")

if __name__ == "__main__":
    # Create a 50MB file for testing
    create_large_file("input_data.txt", 50)