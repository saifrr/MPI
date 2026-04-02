# word_count_mpi.py
from mpi4py import MPI
import time

def main():
    # 1. Initialization
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()

    # Variables to hold data
    data_chunks = None
    local_data = []

    # 2. Master Process (Rank 0) Reads and Partitions Data
    if rank == 0:
        print(f"--- Starting Parallel Word Count with {size} processes ---")
        start_time = time.time()
        
        try:
            with open("input_data.txt", "r") as f:
                all_lines = f.readlines()
        except FileNotFoundError:
            print("Error: 'input_data.txt' not found. Run generate_data.py first.")
            comm.Abort()

        # Determine chunk size
        total_lines = len(all_lines)
        print(f"Master: Read {total_lines} lines of text.")
        
        # Partition lines among processes (List of Lists)
        # Using simple slicing logic
        chunk_size = total_lines // size
        data_chunks = [all_lines[i:i + chunk_size] for i in range(0, total_lines, chunk_size)]
        
        # Handle remainder lines (give to last process)
        if len(data_chunks) > size:
            data_chunks[-2].extend(data_chunks[-1])
            data_chunks.pop()

    # 3. Scatter: Send chunks from Master to all Workers
    # scatter() distributes elements of a list to processes
    local_data = comm.scatter(data_chunks, root=0)

    # 4. Local Processing (The 'Map' Step)
    # Each process counts words in its own list of lines
    local_word_count = 0
    
    for line in local_data:
        words = line.split()
        local_word_count += len(words)
    
    print(f"Process {rank}: Counted {local_word_count} words.")

    # 5. Reduce: Aggregate results back to Master
    # reduce() takes local results and applies an operation (SUM)
    global_word_count = comm.reduce(local_word_count, op=MPI.SUM, root=0)

    # 6. Final Output
    if rank == 0:
        end_time = time.time()
        print("-" * 30)
        print(f"Total Word Count: {global_word_count}")
        print(f"Time Taken: {end_time - start_time:.4f} seconds")
        print("-" * 30)

if __name__ == "__main__":
    main()