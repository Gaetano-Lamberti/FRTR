% Example 5.6 - autocatalytic A + R -> 2R: CSTR, CSTR+PFR, recycle
k = 0.50;  CA0 = 1.00;  Xf = 0.90;   % L/(mol min), mol/L
r = @(X) k*CA0^2*X.*(1 - X);         % CR = CA0 X, pure A feed
I = @(X1, X2) CA0*integral(@(x) 1./r(x), X1, X2);
fprintf('(a) CSTR:       tau = %.1f min\n', CA0*Xf/r(Xf))
t1 = CA0*0.5/r(0.5);  t2 = I(0.5, Xf);
fprintf('(b) CSTR + PFR: tau = %.2f + %.2f = %.1f min\n', ...
        t1, t2, t1 + t2)
tau = @(R) (R + 1)*I(R/(R + 1)*Xf, Xf);   % Eq. (5.13)
for R = [0.05 0.2 0.5 1 2]
    fprintf('    R = %4.2f: tau = %.2f min\n', R, tau(R))
end
[Ro, tmin] = fminbnd(tau, 0.01, 10);
X1 = Ro/(Ro + 1)*Xf;
fprintf('(c) R_opt = %.2f, tau = %.1f min, X_A1 = %.2f\n', ...
        Ro, tmin, X1)
fprintf('    1/r inlet = %.1f, mean = %.1f L min/mol\n', ...
        1/r(X1), I(X1, Xf)/CA0/(Xf - X1))
