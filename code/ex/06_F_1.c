/*@snip main*/
#include <stdio.h>
int main()
{
   int n, a, b, k;

   a = 0;                          /* penultimo dato letto */
   b = 0;                          /* ultimo dato letto: il candidato */
   k = 0;                          /* dati validi letti finora */
   scanf("%d", &n);
   while (n > 0)
   {
      /* arrivato n, si puo' giudicare b, che ora conosce il vicino destro */
      if (k == 1)                  /* b e' il primo dato: solo il vicino destro */
      {
         if (b > n)
            printf("%d\n", b);
         else
            printf("0\n");
      }
      else if (k >= 2)             /* b e' interno: due vicini, come in 3.3 */
      {
         if (b > a && b > n)
            printf("%d\n", b);
         else
            printf("0\n");
      }
      a = b;
      b = n;
      k++;
      scanf("%d", &n);
   }
   /* dopo il terminatore resta da giudicare l'ultimo dato, b */
   if (k == 1)
      printf("%d\n", b);           /* unico dato: nessun vicino */
   else if (k >= 2)
   {
      if (b > a)                   /* ultimo dato: solo il vicino sinistro */
         printf("%d\n", b);
      else
         printf("0\n");
   }
   return 0;
}
/*@end*/
