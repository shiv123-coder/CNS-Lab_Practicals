#include <stdio.h>
#include <string.h>
void main() 
{
    int i, j, keylen, msglen;
    char input[100], key[30], temp[30], quot[100], rem[30], key1[30];

    printf("Enter Data: ");
    scanf("%s", input);
    printf("Enter Key: ");
    scanf("%s", key);

    msglen = strlen(input);
    keylen = strlen(key);

    strcpy(key1, key);

    // Append zeros to input
    for (i = 0; i < keylen ; i++)
        input[msglen + i] = '0';

    // Initialize temp with first part of input
    for (i = 0; i < keylen; i++)
        temp[i] = input[i];

    // CRC division process
    for (i = 0; i < msglen; i++) {
        quot[i] = temp[0];

        if (quot[i] == '0') {
            for (j = 0; j < keylen; j++)
                key[j] = '0';
        } else {
            for (j = 0; j < keylen; j++)
                key[j] = key1[j];
        }

        for (j = 0; j < keylen ; j++) {
            if (temp[j] == key[j])
                rem[j-1] = '0';
            else
                rem[j-1] = '1';
        }

        rem[keylen - 1] = input[i + keylen];

        strcpy(temp, rem);
    }

    // Null-terminate quotient for safe printing
    strcpy(rem, temp);

    printf("\nQuotient is: ");
    for (i=0;i<msglen;i++)
    	printf("%c",quot[i]);

    printf("\nRemainder is: ");
    for (i = 0; i < keylen - 1; i++)
        printf("%c", rem[i]);

    printf("\nFinal data is: ");
    for (i = 0; i < msglen; i++)
        printf("%c", input[i]);
    for (i = 0; i < keylen - 1; i++)
        printf("%c", rem[i]);

    printf("\n");

}
