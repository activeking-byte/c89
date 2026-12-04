/*@snip main*/
#include <stdio.h>

void Ruota(int *a, int *b, int *c)
{
   int t;

   t = *a;
   *a = *b;
   *b = *c;
   *c = t;
}

int main()
{
   int x, y, z, k, i;

   scanf("%d %d %d", &x, &y, &z);
   scanf("%d", &k);
   for (i = 0; i < k; i++)
      Ruota(&x, &y, &z);
   printf("%d %d %d\n", x, y, z);
   return 0;
}
/*@end*/
