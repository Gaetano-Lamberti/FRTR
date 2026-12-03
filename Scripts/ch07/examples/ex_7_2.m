% Example 7.2 - optimal temperature, reversible exothermic A = R
R = 8.314;  Tmax = 370;  Xf = 0.80;
kf = @(T) 0.050*exp(-50e3/R*(1./T - 1/300));   % 1/min
K  = @(T) 100*exp(60e3/R*(1./T - 1/300));      % van 't Hoff
r  = @(X, T) kf(T).*(1 - X) - kf(T)./K(T).*X;  % r/CA0
Xe = @(T) K(T)./(1 + K(T));
fprintf('XAe: 300 K %.2f, 350 K %.2f, 370 K %.2f\n', Xe([300 350 370]))
% (a) best isothermal PFR
tiso = @(T) -log(1 - Xf/Xe(T))/(kf(T)*(1 + 1/K(T)));
[T, t] = fminbnd(tiso, 300, 346);
fprintf('(a) isothermal: T = %.0f K, tau = %.2f min\n', T, t)
% (b) optimal temperature progression, T <= Tmax
Topt = @(X) fminbnd(@(T) -r(X, T), 280, Tmax);
fprintf('    Topt(0.5) = %.0f K, Topt(0.8) = %.0f K\n', Topt(0.5), Topt(0.8))
g = @(X) arrayfun(@(x) 1/r(x, Topt(x)), X);
fprintf('(b) optimal: tau = %.2f min\n', integral(g, 0, Xf))
% (c) adiabatic stages with interstage cooling, dTad = 60 K
o = optimset('TolX', 1e-4, 'TolFun', 1e-6, 'MaxIter', 4000);
for N = [2 3]
    p0 = [333 326 0.54];  if N == 3, p0 = [343 339 332 0.44 0.67]; end
    [p, t] = fminsearch(@(p) tau_stages(p, N, r, Xf, Tmax), p0, o);
    fprintf('(c) %d stages: tau = %.2f min, T_in =%s, X =%s\n', N, t, ...
            sprintf(' %.0f', p(1:N)), sprintf(' %.2f', p(N+1:end)))
end

function tot = tau_stages(p, N, r, Xf, Tmax)
Tin = p(1:N);  Xs = [0, p(N+1:end), Xf];  tot = 0;
for j = 1:N
    a = Xs(j);  b = Xs(j+1);  Tj = @(X) Tin(j) + 60*(X - a);
    if b <= a || Tj(b) > Tmax || r(b, Tj(b)) <= 0
        tot = 1e3;  return                  % infeasible
    end
    tot = tot + integral(@(X) 1./r(X, Tj(X)), a, b);
end
end
