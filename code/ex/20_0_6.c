/*@snip main*/
#include <stdio.h>

int main()
{
   FILE *f;
   int n, m;

   scanf("%d", &n);
   f = fopen("valore.bin", "wb");
   if (f == NULL)
   {
      printf("impossibile creare valore.bin\n");
      return 1;
   }
   fwrite(&n, sizeof(int), 1, f);
   fclose(f);
   f = fopen("valore.bin", "rb");
   if (f == NULL)
   {
      printf("impossibile aprire valore.bin\n");
      return 1;
   }
   fread(&m, sizeof(int), 1, f);
   fclose(f);
   printf("%d\n", m);
   return 0;
}
/*@end*/
