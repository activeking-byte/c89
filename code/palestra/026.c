/*@snip main*/
#include <stdio.h>
#define DIM 100
int main()
{
   int V[DIM], n, i, d, max;

   scanf("%d", &n);
   for (i = 0; i < n; i++)
      scanf("%d", &V[i]);
   max = 0;
   for (i = 0; i < n - 1; i++)
   {
      d = V[i + 1] - V[i];
      if (d < 0)
         d = -d;
      if (d > max)
         max = d;
   }
   printf("%d\n", max);
   return 0;
}
/*@end*/
