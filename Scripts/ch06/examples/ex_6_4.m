% Example 6.4 - series-parallel: optimal PFR and CSTR
% R1: A + B -> C, r1 = k1 CA CB;  R2: 2C -> B + D, r2 = k2 CC^2
k1 = 0.483;  k2 = 0.959;          % L/(mol min), 300 K
pfr = @(tau, C) [-k1*C(1)*C(2);
                 -k1*C(1)*C(2) + k2*C(3)^2;
                  k1*C(1)*C(2) - 2*k2*C(3)^2];  % Eq. (4.44)
t = linspace(0, 10, 2001);
[~, C] = ode45(pfr, t, [1; 1; 0], odeset('RelTol', 1e-10));
[CCmax, i] = max(C(:, 3));
fprintf('PFR:  tau = %.2f min, CC = %.3f, XA = %.2f\n', ...
        t(i), CCmax, 1 - C(i, 1))
% CSTR, Eq. (6.2): C0 - C + tau*R(C) = 0
cstr = @(tau) fsolve(@(C) [1; 1; 0] - C + tau*pfr(0, C), ...
       [0.5; 0.6; 0.2], optimoptions('fsolve', 'Display', 'off'));
CCout = @(tau) [0 0 1]*cstr(tau);
[tau, mCC] = fminbnd(@(tau) -CCout(tau), 0.1, 10);
C = cstr(tau);
fprintf('CSTR: tau = %.2f min, CC = %.3f, XA = %.2f\n', ...
        tau, -mCC, 1 - C(1))
for dt = [0.1 0.05]               % Euler, as in the spreadsheet
    C = [1; 1; 0];
    for i = 1:round(1.5/dt)
        C = C + dt*pfr(0, C);
    end
    fprintf('Euler dt = %.2f: CC(1.5 min) = %.3f\n', dt, C(3))
end
