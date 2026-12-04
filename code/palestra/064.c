/*@snip main*/
#include <stdio.h>

int Binario(int n)
{
   if (n == 0)
      return 0;
   return n % 2 + 10 * Binario(n / 2);
}

int main()
{
   int n;

   scanf("%d", &n);
   printf("%d\n", Binario(n));
   return 0;
}
/*@end*/
