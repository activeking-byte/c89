/*@snip main*/
#include <stdio.h>
int main()
{
   int n, i, x, pari;

   scanf("%d", &n);
   pari = 0;
   for (i = 0; i < n; i++)
   {
      scanf("%d", &x);
      if (x % 2 == 0)
         pari++;
   }
   printf("%d\n", pari);
   return 0;
}
/*@end*/
