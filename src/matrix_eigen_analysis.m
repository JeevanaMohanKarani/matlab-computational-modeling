% Matrix Eigenvalue & Variance Analysis
A = [4.0, 1.8, 0.6;
     1.8, 3.2, 0.9;
     0.6, 0.9, 2.5];

[V, D] = eig(A);
eigenvalues = sort(diag(D), 'descend');
explained_ratio = eigenvalues / sum(eigenvalues);

disp('Sorted Eigenvalues:');
disp(eigenvalues);
disp('Explained Variance Ratio:');
disp(explained_ratio);
