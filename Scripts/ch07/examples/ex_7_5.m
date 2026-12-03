% Example 7.5 - accumulation in batch and semibatch reactors
k = 2.0;  dH = 150e3;  rcp = 4000;       % m3/(kmol h), kJ/kmol, kJ/(m3 K)
t = linspace(0, 3, 601);
fprintf('batch: dTacc(0) = %.0f K\n', dH*2/(rcp*1.5))
opt = odeset('RelTol', 1e-10, 'MaxStep', 0.005);
for tf = [1 2]
    f = @(t, y) sb(t, y, k, 0.5/tf*(t < tf));
    [~, Y] = ode45(f, t, [2; 0; 1], opt);
    dTacc = dH*min(Y(:,1), Y(:,2))./(rcp*Y(:,3));   % Eq. (7.8)
    [m, i] = max(dTacc);
    fprintf('feed in %g h: max dTacc = %.0f K at t = %.2f h\n', tf, m, t(i))
end

function dy = sb(~, y, k, vf)             % Example 5.7
rV = k*y(1)*y(2)/y(3);
dy = [-rV; 4.0*vf - rV; vf];
end
