/* Schema: accumulatore (lezione 6). Somma e prodotto dei dati fino a 0 escluso. */
#include <stdio.h>

/*@snip main*/
int main()
{
   int n, somma, prodotto;
   somma = 0;                /* somma di nessun dato */
   prodotto = 1;             /* prodotto di nessun dato */
   scanf("%d", &n);
   while (n != 0) {
      somma = somma + n;
      prodotto = prodotto * n;
      scanf("%d", &n);
   }
   printf("somma %d prodotto %d\n", somma, prodotto);
   return 0;
}
/*@end*/
