/* Schema: contatore (lezione 6). Conta i dati pari, fino a un negativo escluso. */
#include <stdio.h>

/*@snip main*/
int main()
{
   int n, c;
   c = 0;                    /* nessun dato esaminato: nessun pari */
   scanf("%d", &n);
   while (n >= 0) {
      if (n % 2 == 0)
         c = c + 1;          /* il dato ha la proprieta': uno in piu' */
      scanf("%d", &n);
   }
   printf("pari: %d\n", c);
   return 0;
}
/*@end*/
