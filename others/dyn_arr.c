# include <stdio.h>
# include <stdlib.h>
# define INIT_SIZE 10

typedef struct {
    int count;
    size_t capacity;
    int* arr;
} Header;

# define push(arr, x)                                                       \
    do {                                                                    \
        if (arr == NULL) {                                                  \
            Header* header = malloc(sizeof(Header) + sizeof(x)* INIT_SIZE);                                                     \
            header->count = 0;                                              \
            header->capacity = INIT_SIZE;                                   \
            arr = (void*)(header + 1);                                      \
        }                                                                   \
        Header* header = (Header*)(arr) - 1;                                \
        if (header->capacity <= header->count) {                            \
            header->capacity *= 2;                                          \
            Header* tmp = realloc(header, sizeof(Header) + sizeof(x)*(header->capacity));                                            \
            if (tmp == NULL) abort();                                       \
            header = tmp;                                                   \
            (arr) = (void*)(header+1);                                      \
        }                                                                   \
        (arr)[header->count++] = x;                                         \
    } while(0);                                                             \

# define len(arr) ((Header*)(arr) - 1)->count

# define pop(arr) (arr)[((Header*)(arr) - 1)->count--]

# define free_arr(arr) free((Header*)arr - 1)

void main() {
    int* arr = NULL;
    push(arr, 67);
    push(arr, 69);
    push(arr, 420);
    push(arr, 80085);
    printf("%f\n", pop(arr));
    size_t i;
    for (i=0; i < len(arr); i++) {
        printf("%u => %d\n", i, arr[i]);
    }
    free_arr(arr);
}