% Example 7.1 - adiabatic reactors, exothermic A -> R
R = 8.314;  Ea = 70e3;  k300 = 0.010;    % J/(mol K), J/mol, 1/min
dH = -150;  CA0 = 2.0;  rcp = 4.0;       % kJ/mol, mol/L, kJ/(L K)
T0 = 300;  X = 0.90;
k = @(T) k300*exp(-Ea/R*(1./T - 1/300));
dTad = -dH*CA0/rcp;                      % Eq. (7.4)
T = @(X) T0 + dTad*X;                    % adiabatic line
f = @(X) 1./(k(T(X)).*(1 - X));          % 1/(-rA/CA0)
fprintf('dTad = %.0f K, T(0.9) = %.1f K\n', dTad, T(X))
fprintf('isothermal batch: t = %.0f min\n', log(10)/k(T0))
fprintf('adiabatic batch/PFR: t = %.1f min\n', integral(f, 0, X))
fprintf('adiabatic CSTR: tau = %.1f min\n', X*f(X))
Xm = fminbnd(f, 0, 0.99);                % minimum of the Levenspiel plot
t1 = Xm*f(Xm);  t2 = integral(f, Xm, X);
fprintf('CSTR to X = %.2f (%.1f min) + PFR (%.1f min) = %.1f min\n', ...
        Xm, t1, t2, t1 + t2)
