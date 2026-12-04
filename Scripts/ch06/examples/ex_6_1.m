% Example 6.1 - parallel reactions of different orders
k1 = 0.50;  k2 = 0.50;            % 1/min, L/(mol min)
v0 = 10;  CA0 = 1.0;  X = 0.90;   % L/min, mol/L
r1  = @(C) k1*C;                  % A -> R (desired)
r2  = @(C) k2*C.^2;               % A -> S
phi = @(C) r1(C)./(r1(C) + r2(C));        % Eq. (6.16)
Cf = CA0*(1 - X);
PhiC = phi(Cf);                   % CSTR, Eq. (6.13)
tauC = (CA0 - Cf)/(r1(Cf) + r2(Cf));
PhiP = integral(phi, Cf, CA0)/(CA0 - Cf);   % PFR, Eq. (6.12)
tauP = integral(@(C) 1./(r1(C) + r2(C)), Cf, CA0);
fprintf('CSTR: Phi = %.3f, Y = %.3f, S = %.1f, tau = %.2f min, V = %.0f L\n', ...
        PhiC, PhiC*X, PhiC/(1 - PhiC), tauC, v0*tauC)   % S = Phi/(1 - Phi)
fprintf('PFR:  Phi = %.3f, Y = %.3f, S = %.1f, tau = %.2f min, V = %.0f L\n', ...
        PhiP, PhiP*X, PhiP/(1 - PhiP), tauP, v0*tauP)
C0d = 0.20;                       % diluted feed, PFR
fprintf('PFR, CA0 = 0.2: Phi = %.2f\n', ...
        integral(phi, 0.1*C0d, C0d)/(0.9*C0d))
