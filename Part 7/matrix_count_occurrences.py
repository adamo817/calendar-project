def count_occurrences(matrix, number):
    for row in matrix:
        row_count = 0
        for value in row:
            if value == number:
                row_count += 1
        print(row_count)
    

def main():
    matrix = [
        [1,2,3],
        [4,2,5],
        [6,2,2]
    ]
    count_occurrences(matrix, 2)
    

if __name__ == "__main__":
    main()




