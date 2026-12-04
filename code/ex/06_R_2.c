/*@snip main*/
#include <stdio.h>
int main()
{
   int t, prec, d, sbalzo, letture;

   letture = 0;
   sbalzo = 0;
   prec = 0;
   scanf("%d", &t);
   while (t != 999)
   {
      if (letture > 0)              /* il precedente esiste solo dalla seconda lettura */
      {
         d = t - prec;
         if (d < 0)
            d = -d;
         if (d > sbalzo)
            sbalzo = d;
      }
      letture++;
      prec = t;
      scanf("%d", &t);
   }
   if (letture < 2)
      printf("servono due letture\n");
   else
      printf("sbalzo massimo: %d\n", sbalzo);
   return 0;
}
/*@end*/
