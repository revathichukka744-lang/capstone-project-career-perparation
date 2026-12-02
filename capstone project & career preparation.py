#include <stdio.h>
#include <string.h>

struct Student {
    int id;
    char name[30];
    float marks;
};

struct Student s[100];
int n = 0;

void addStudent() {
    printf("Enter ID: ");
    scanf("%d", &s[n].id);
    printf("Enter Name: ");
    scanf("%s", s[n].name);
    printf("Enter Marks: ");
    scanf("%f", &s[n].marks);
    n++;
    printf("Student Added Successfully!\n");
}

void viewStudents() {
    int i;
    if(n == 0) { printf("No Records Found\n"); return; }
    printf("\nID\tName\tMarks\n");
    for(i = 0; i < n; i++)
        printf("%d\t%s\t%.2f\n", s[i].id, s[i].name, s[i].marks);
}

void searchStudent() {
    int id, i, found = 0;
    printf("Enter ID to Search: ");
    scanf("%d", &id);
    for(i = 0; i < n; i++) {
        if(s[i].id == id) {
            printf("Found: %s Marks: %.2f\n", s[i].name, s[i].marks);
            found = 1;
        }
    }
    if(!found) printf("Not Found\n");
}

void deleteStudent() {
    int id, i, j, found = 0;
    printf("Enter ID to Delete: ");
    scanf("%d", &id);
    for(i = 0; i < n; i++) {
        if(s[i].id == id) {
            for(j = i; j < n-1; j++) s[j] = s[j+1];
            n--; found = 1;
            printf("Deleted Successfully\n");
            break;
        }
    }
    if(!found) printf("Not Found\n");
}

void saveToFile() {
    FILE *fp = fopen("students.txt", "w");
    int i;
    for(i = 0; i < n; i++)
        fprintf(fp, "%d %s %.2f\n", s[i].id, s[i].name, s[i].marks);
    fclose(fp);
    printf("Saved to File!\n");
}

int main() {
    int ch;
    while(1) {
        printf("\n--- STUDENT MANAGEMENT SYSTEM ---\n");
        printf("1. Add\n2. View\n3. Search\n4. Delete\n5. Save to File\n6. Exit\n");
        printf("Enter Choice: ");
        scanf("%d", &ch);
        if(ch == 1) addStudent();
        else if(ch == 2) viewStudents();
        else if(ch == 3) searchStudent();
        else if(ch == 4) deleteStudent();
        else if(ch == 5) saveToFile();
        else if(ch == 6) break;
        else printf("Invalid Choice\n");
    }
    return 0;
}