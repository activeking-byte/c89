/*@snip main*/
#include <stdio.h>
int main()
{
   int n, resto, rovesciato;

   scanf("%d", &n);
   rovesciato = 0;
   resto = n;                       /* si lavora su una copia: n serve ancora per il confronto */
   while (resto > 0)
   {
      rovesciato = rovesciato * 10 + resto % 10;
      resto = resto / 10;
   }
   if (rovesciato == n)
      printf("palindromo\n");
   else
      printf("non palindromo\n");
   return 0;
}
/*@end*/
