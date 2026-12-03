/*@snip main*/
#include <stdio.h>
#define MAX 10
int main()
{
   int M[MAX][MAX];
   int r, c, i, j, k, presente, inTutte, trovato;

   scanf("%d%d", &r, &c);
   for (i = 0; i < r; i++)
      for (j = 0; j < c; j++)
         scanf("%d", &M[i][j]);

   trovato = 0;
   for (i = 0; i < r && !trovato; i++)          /* candidato M[i][0] */
   {
      inTutte = 1;
      for (j = 1; j < c && inTutte; j++)        /* per ogni altra colonna j... */
      {
         presente = 0;
         for (k = 0; k < r && !presente; k++)   /* ...esiste una riga k che lo contiene? */
            if (M[k][j] == M[i][0])
               presente = 1;
         if (!presente)
            inTutte = 0;
      }
      if (inTutte)
      {
         trovato = 1;
         printf("comune a tutte le colonne: %d\n", M[i][0]);
      }
   }
   if (!trovato)
      printf("nessun valore comune\n");
   return 0;
}
/*@end*/
