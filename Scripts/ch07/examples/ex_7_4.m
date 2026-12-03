% Example 7.4 - cooled PFR: hot spot and parametric sensitivity
R = 8.314;  Ea = 70e3;  k300 = 0.010;
dTad = 75;  beta = 0.20;                 % K, Ua/(rho cp) in 1/min
k = @(T) k300*exp(-Ea/R*(1./T - 1/300));
opt = odeset('RelTol', 1e-9, 'MaxStep', 0.1);
for Tc = [300 305 310 315 318]
    f = @(tau, y) [k(y(2))*(1 - y(1));               % Eqs. (7.7)
                   dTad*k(y(2))*(1 - y(1)) - beta*(y(2) - Tc)];
    [t, Y] = ode45(f, 0:0.05:200, [0; Tc], opt);
    [Th, i] = max(Y(:, 2));
    fprintf('Tc = %d K: hot spot +%4.1f K at tau = %5.1f min, ', ...
            Tc, Th - Tc, t(i))
    fprintf('X(100) = %.2f\n', Y(t == 100, 1))
end
