/*@snip main*/
#include <stdio.h>
int main()
{
   char c, corr;
   int cont;

   cont = 0;                       /* nessuna corsa aperta */
   corr = ' ';
   scanf(" %c", &c);               /* lo spazio salta spazi e a capo */
   while (c >= 'a' && c <= 'z')
   {
      if (cont > 0 && c == corr)
         cont++;
      else
      {
         if (cont > 0)             /* chiude la corsa precedente, se c'e' */
         {
            printf("%c", corr);
            if (cont > 1)
               printf("%d", cont);
         }
         corr = c;
         cont = 1;
      }
      scanf(" %c", &c);
   }
   if (cont > 0)                   /* l'ultima corsa non e' ancora stampata */
   {
      printf("%c", corr);
      if (cont > 1)
         printf("%d", cont);
   }
   printf("\n");
   return 0;
}
/*@end*/
