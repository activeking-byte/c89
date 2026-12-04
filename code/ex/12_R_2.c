/*@snip main*/
#include <stdio.h>

int Radice(int n)
{
   int inf, sup, med, r;

   inf = 0;
   sup = n;
   r = 0;                           /* il piu' grande k provato finora con k * k <= n */
   while (inf <= sup)
   {
      med = (inf + sup) / 2;
      if (med * med <= n)
      {
         r = med;
         inf = med + 1;
      }
      else
         sup = med - 1;
   }
   return r;
}

int main()
{
   int n, r, k;

   k = 0;
   scanf("%d", &n);
   while (n != -1)
   {
      r = Radice(n);
      printf("radice di %d: %d\n", n, r);
      if (r * r == n)
         k++;
      scanf("%d", &n);
   }
   printf("quadrati perfetti: %d\n", k);
   return 0;
}
/*@end*/
