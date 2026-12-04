% Example 6.3 - maximum of the intermediate, A -> R -> S
k1 = 0.20;  k2 = 0.10;            % 1/min
t  = log(k2/k1)/(k2 - k1);        % PFR, Eq. (6.17)
CR = (k1/k2)^(k2/(k2 - k1));
fprintf('PFR:  tau = %.2f min, CR/CA0 = %.3f, XA = %.2f\n', ...
        t, CR, 1 - exp(-k1*t))
t  = 1/sqrt(k1*k2);               % CSTR, Eq. (6.18)
CR = 1/(sqrt(k2/k1) + 1)^2;
fprintf('CSTR: tau = %.2f min, CR/CA0 = %.3f, XA = %.3f\n', ...
        t, CR, 1 - 1/(1 + k1*t))
