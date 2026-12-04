/*@snip main*/
#include <stdio.h>

int Appendi(char D[], char S[])
{
   int k, i;

   k = 0;
   while (D[k] != '\0')       /* k = lunghezza di D: D[k] e' il terminatore */
      k++;
   i = 0;
   while (S[i] != '\0')
   {
      D[k] = S[i];
      k++;
      i++;
   }
   D[k] = '\0';               /* il vecchio terminatore e' stato coperto */
   return k;
}

int main()
{
   char A[200], B[100];
   int L;

   scanf("%99s %99s", A, B);
   L = Appendi(A, B);
   printf("%s %d\n", A, L);
   return 0;
}
/*@end*/
