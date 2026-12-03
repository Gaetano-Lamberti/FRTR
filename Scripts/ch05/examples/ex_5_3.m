% Example 5.3 - gas-phase PFR, A -> 2R, first order
k = 0.050;  nA0 = 1.0;  X = 0.90; % 1/s, mol/s
C0 = 1e5/(8.314*500);             % mol/m3, pure A
v0 = nA0/C0;  eps = 1.0;          % nu = 1, xA0 = 1
kt = (1 + eps)*log(1/(1 - X)) - eps*X;      % Eq. (5.11)
fprintf('V = %.2f m3 (Eq. 5.11)\n', kt/k*v0)
r = @(xi) k*C0*(nA0 - xi)./(nA0 + xi);      % extent form
fprintf('V = %.2f m3 (extent)\n', integral(@(x) 1./r(x), 0, 0.9))
V0 = log(1/(1 - X))/k*v0;         % eps neglected
f  = @(X) 2*log(1/(1 - X)) - X - k*V0/v0;
fprintf('eps = 0: V = %.2f m3 gives only X = %.2f\n', ...
        V0, fzero(f, [0.01 0.999]))
