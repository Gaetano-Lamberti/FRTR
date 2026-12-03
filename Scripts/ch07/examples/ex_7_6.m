% Example 7.6 - temperature and yield, series-parallel system
R = 8.314;  Tref = 315;
kref = [0.689 1.71];  Ea = [18.6e3 30.4e3];   % Example 4.22
tg = linspace(0, 20, 20001);
for T = [280 300 330 360]
    kk = kref.*exp(-Ea/R*(1/T - 1/Tref));
    f = @(tau, C) [-kk(1)*C(1)*C(2);                  % Eq. (4.44)
                   -kk(1)*C(1)*C(2) + kk(2)*C(3)^2;
                    kk(1)*C(1)*C(2) - 2*kk(2)*C(3)^2];
    [~, C] = ode45(f, tg, [1; 1; 0], odeset('RelTol', 1e-10));
    [m, i] = max(C(:, 3));
    fprintf('T = %d K: CC,max = %.3f mol/L at tau = %.2f min\n', T, m, tg(i))
end
