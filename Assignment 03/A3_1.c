#include <stdio.h>

int main()
{
    int data[10];
    int datasent[10], c, c1, c2, c3, i;

    printf("Enter 4 bits of data one by one:\n");
    scanf("%d", &data[0]);
    scanf("%d", &data[1]);
    scanf("%d", &data[2]);
    scanf("%d", &data[3]);

    // Calculation of even parity bits
    datasent[0] = data[0];
    datasent[1] = data[1];
    datasent[2] = data[2];
    datasent[4] = data[3];

    datasent[6] = datasent[0] ^ datasent[2] ^ datasent[4]; // parity 1
    datasent[5] = datasent[0] ^ datasent[1] ^ datasent[4]; // parity 2
    datasent[3] = datasent[0] ^ datasent[1] ^ datasent[2]; // parity 3

    printf("\nEncoded data is:\n");
    for (i = 0; i < 7; i++)
        printf("%d ", datasent[i]);

    printf("\n\nEnter received data bits one by one:\n");
    int datarecv[10];
    for (i = 0; i < 7; i++)
        scanf("%d", &datarecv[i]);

    c1 = datarecv[6] ^ datarecv[4] ^ datarecv[2] ^ datarecv[0];
    c2 = datarecv[5] ^ datarecv[4] ^ datarecv[1] ^ datarecv[0];
    c3 = datarecv[3] ^ datarecv[2] ^ datarecv[1] ^ datarecv[0];
    c = c3 * 4 + c2 * 2 + c1;

    if (c == 0)
        printf("\nNo error while transmission of data\n");
    else
    {
        printf("\nError on position %d\n", c);

        printf("Data sent : ");
        for (i = 0; i < 7; i++)
            printf("%d ", datasent[i]);

        printf("\nData received : ");
        for (i = 0; i < 7; i++)
            printf("%d ", datarecv[i]);

        printf("\nCorrect message is : ");

        // If error bit is 1, flip it
        if (datarecv[7 - c] == 0)
            datarecv[7 - c] = 1;
        else
            datarecv[7 - c] = 0;

        for (i = 0; i < 7; i++)
            printf("%d ", datarecv[i]);
    }

    return 0;
}