% Example 5.4 - cascade of N equal CSTRs, first order
X = 0.90;
ktP = log(1/(1 - X));             % PFR
for N = [1 2 3 4 5 10]
    kt = N*((1 - X)^(-1/N) - 1);  % Eq. (5.12) solved for k tau
    fprintf('N = %2d: k tau = %.2f, ratio to PFR = %.2f\n', ...
            N, kt, kt/ktP)
end
fprintf('PFR:    k tau = %.2f\n', ktP)
